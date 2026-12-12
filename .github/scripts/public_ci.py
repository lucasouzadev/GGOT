"""Secret-free policy/document checks; never builds the app."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import unicodedata
from urllib.parse import unquote
import yaml
from openapi_spec_validator import validate_spec

class CheckFailure(Exception):
    pass

class StrictLoader(yaml.SafeLoader):
    pass

StrictLoader.yaml_implicit_resolvers = {
    key: [(tag, pattern) for tag, pattern in entries if tag != "tag:yaml.org,2002:bool"]
    for key, entries in yaml.SafeLoader.yaml_implicit_resolvers.items()
}
StrictLoader.add_implicit_resolver(
    "tag:yaml.org,2002:bool", re.compile(r"^(?:true|false|True|False|TRUE|FALSE)$"), list("tTfF")
)

def unique_mapping(loader, node, deep=False):
    loader.flatten_mapping(node)
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in result:
            raise CheckFailure("Duplicate YAML key")
        result[key] = loader.construct_object(value_node, deep=deep)
    return result

StrictLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique_mapping)

def read_yaml(text):
    try:
        return yaml.load(text, Loader=StrictLoader)
    except CheckFailure:
        raise
    except yaml.YAMLError:
        raise CheckFailure("Invalid YAML syntax") from None

def events(workflow):
    value = workflow.get("on", {})
    if isinstance(value, str):
        return {value}
    if isinstance(value, list):
        return set(value)
    return set(value) if isinstance(value, dict) else set()

def strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)

def workflow_errors(workflow, approved_environments=(), workflow_path=None):
    errors = []
    if not isinstance(workflow, dict):
        return ["WORKFLOW_MAPPING"]
    triggers = events(workflow)
    if not triggers or not triggers <= {"pull_request", "push", "workflow_dispatch"}:
        errors.append("UNSAFE_TRIGGER")
    if workflow.get("permissions") != {"contents": "read"}:
        errors.append("ROOT_PERMISSIONS")
    global_values = {key: value for key, value in workflow.items() if key != "jobs"}
    if any(re.search(r"\bsecrets\s*(?:\.|\[)", value) for value in strings(global_values)):
        errors.append("GLOBAL_SECRET_REFERENCE_NOT_ALLOWED")
    jobs = workflow.get("jobs", {})
    if not isinstance(jobs, dict) or not jobs:
        return errors + ["JOBS_REQUIRED"]
    for job in jobs.values():
        if not isinstance(job, dict):
            errors.append("JOB_MAPPING")
            continue
        if job.get("permissions", {"contents": "read"}) != {"contents": "read"}:
            errors.append("JOB_PERMISSIONS")
        if "uses" in job:
            errors.append("REUSABLE_WORKFLOW_NEEDS_REVIEW")
        environment = job.get("environment")
        environment = environment.get("name") if isinstance(environment, dict) else environment
        privileged = triggers == {"workflow_dispatch"} and environment in approved_environments
        native_workflow = workflow_path == "m1-native-smoke.yml"
        native_qa = (
            native_workflow
            and triggers == {"workflow_dispatch"}
            and environment == "m1-native-qa"
            and job.get("if") == "github.ref == 'refs/heads/main' && vars.M1_NATIVE_QA_ENABLED == 'true'"
        )
        if native_workflow and not native_qa:
            errors.append("NATIVE_QA_REQUIRES_MANUAL_PROTECTED_MAIN")
        allowed_runners = {"ubuntu-24.04", "macos-15"} if native_qa else {"ubuntu-24.04"}
        if job.get("runs-on") not in allowed_runners:
            errors.append("RUNNER_NOT_APPROVED")
        if any(re.search(r"\bsecrets\s*(?:\.|\[)", value) for value in strings(job)) and not privileged:
            errors.append("SECRETS_REQUIRE_APPROVED_MANUAL_ENVIRONMENT")
        for step in job.get("steps", []):
            if not isinstance(step, dict):
                errors.append("STEP_MAPPING")
                continue
            action = step.get("uses")
            if action:
                if not re.fullmatch(r"[\w.-]+/[\w./-]+@[0-9a-f]{40}", action):
                    errors.append("ACTION_NOT_SHA_PINNED")
                if action.startswith("actions/checkout@"):
                    config = step.get("with", {})
                    if config.get("persist-credentials") is not False:
                        errors.append("CHECKOUT_PERSISTS_CREDENTIALS")
                    ref = str(config.get("ref", ""))
                    if not (re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", ref)
                            or ref == "$" + "{{ github.event.pull_request.head.sha || github.sha }}"):
                        errors.append("CHECKOUT_REF_NOT_IMMUTABLE")
            run = step.get("run", "")
            if not isinstance(run, str):
                errors.append("RUN_STRING_REQUIRED")
                continue
            if re.search(r"\$\{\{\s*github\.event\.", run):
                errors.append("UNTRUSTED_CONTEXT_IN_SCRIPT")
            if re.search(r"\bcurl\b[^\n|]*\|\s*(?:ba)?sh\b", run):
                errors.append("REMOTE_SCRIPT_PIPE")
            build = re.search(
                r"(?m)^\s*(?:flutter\s+build\b|(?:\./)?mvnw?\s+(?=[^\n]*(?:package|install|deploy|verify)\b)|(?:\./)?gradlew?\s+(?=[^\n]*(?:assemble|bundle|build|publish)\b)|(?:docker|podman)\s+build\b|npm\s+run\s+build\b)", run
            )
            if "m1_native_smoke.sh" in run and not native_qa:
                errors.append("NATIVE_SMOKE_REQUIRES_PROTECTED_JOB")
            if build and not (privileged or native_qa):
                errors.append("BUILD_REQUIRES_APPROVED_MANUAL_ENVIRONMENT")
    return sorted(set(errors))

def resolve_local_refs(spec):
    count = 0
    def walk(value):
        nonlocal count
        if isinstance(value, dict):
            for key, child in value.items():
                if key in {"$ref", "$dynamicRef", "$recursiveRef"}:
                    if not isinstance(child, str) or not child.startswith("#/"):
                        raise CheckFailure("External or unsupported schema reference")
                    current = spec
                    try:
                        for token in child[2:].split("/"):
                            token = unquote(token).replace("~1", "/").replace("~0", "~")
                            current = current[int(token)] if isinstance(current, list) else current[token]
                    except (KeyError, ValueError, IndexError, TypeError):
                        raise CheckFailure("Unresolved local schema reference") from None
                    count += 1
                walk(child)
        elif isinstance(value, list):
            for child in value:
                walk(child)
    walk(spec)
    return count

def validate_contract(spec):
    if not isinstance(spec, dict) or spec.get("openapi") != "3.1.0":
        raise CheckFailure("Expected OpenAPI 3.1.0")
    references = resolve_local_refs(spec)
    try:
        validate_spec(spec)
    except Exception as error:
        raise CheckFailure("OpenAPI schema validation failed: " + type(error).__name__) from None
    operation_ids = []
    for item in spec.get("paths", {}).values():
        for method, operation in item.items():
            if method.lower() in {"get", "put", "post", "delete", "patch", "options", "head", "trace"}:
                if not isinstance(operation.get("responses"), dict) or not operation["responses"]:
                    raise CheckFailure("Operation response contract is required")
                operation_ids.append(operation.get("operationId"))
    if any(not value for value in operation_ids) or len(set(operation_ids)) != len(operation_ids):
        raise CheckFailure("Missing or duplicate operationId")
    return {"operations": len(operation_ids), "local_references": references}

SECRET_PATTERNS = {
    "private-key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    "github-token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36,255}\b"),
    "github-fine-grained": re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,255}\b"),
    "aws-access-key": re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b"),
    "jwt": re.compile(r"\beyJ[A-Za-z0-9_-]{8,}\.eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{16,}\b"),
}

def secret_kinds(text):
    return sorted(name for name, pattern in SECRET_PATTERNS.items() if pattern.search(text))

def visible_lines(text):
    fenced = False
    marker = ""
    for number, line in enumerate(text.splitlines(), 1):
        fence = re.match(r"^\s*([\x60~]{3,})", line)
        if fence:
            if not fenced:
                fenced, marker = True, fence.group(1)[0]
            elif fence.group(1)[0] == marker:
                fenced = False
            continue
        if not fenced:
            yield number, line

def heading_anchors(path):
    counts, result = {}, set()
    for _, line in visible_lines(path.read_text(encoding="utf-8")):
        match = re.match(r"^\s{0,3}#{1,6}\s+(.+?)\s*#*\s*$", line)
        if not match:
            continue
        heading = re.sub(r"<[^>]+>", "", match.group(1)).lower().replace(" ", "-")
        slug = "".join(c for c in heading if c in "-_" or unicodedata.category(c)[0] in {"L", "N", "M"})
        sequence = counts.get(slug, 0)
        counts[slug] = sequence + 1
        result.add(slug + ("-" + str(sequence) if sequence else ""))
    return result

def markdown_links(root, paths):
    count = 0
    anchors_checked = 0
    for path in paths:
        if path.suffix != ".md":
            continue
        for line_number, line in visible_lines(path.read_text(encoding="utf-8")):
            links = re.findall(r"\]\(([^)\s]+)\)", line)
            definition = re.match(r"^\s*\[[^\]]+\]:\s*(\S+)", line)
            if definition:
                links.append(definition.group(1))
            for href in links:
                href = href.removeprefix("<").removesuffix(">")
                if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", href):
                    continue
                location, separator, anchor = href.partition("#")
                destination = path if not location else (
                    root / unquote(location.lstrip("/")) if location.startswith("/")
                    else path.parent / unquote(location)
                )
                if not destination.resolve().is_relative_to(root):
                    raise CheckFailure("Markdown link escapes repository")
                if not destination.exists():
                    raise CheckFailure("Broken Markdown destination: " + path.relative_to(root).as_posix() + ":" + str(line_number))
                count += 1
                first_party = not path.relative_to(root).as_posix().startswith((".claude/", "docs/agents/standard/"))
                if separator and anchor and destination.suffix == ".md" and first_party and not re.fullmatch(r"L\d+(?:-L\d+)?", anchor):
                    if unquote(anchor) not in heading_anchors(destination):
                        raise CheckFailure("Broken Markdown heading anchor: " + path.relative_to(root).as_posix() + ":" + str(line_number))
                    anchors_checked += 1
    return {"relative_links": count, "first_party_heading_anchors": anchors_checked}

def describe_context(event_name, event):
    pull = event.get("pull_request", {})
    fork = bool(pull.get("head", {}).get("repo", {}).get("fork", False))
    return {"event": event_name, "pull_request_fork": fork, "privileged_operations_enabled": False}

def check_repository(root):
    tracked = subprocess.check_output(["git", "-C", str(root), "ls-files", "-z"]).decode().split("\0")
    paths = []
    secrets_scanned = 0
    for rel in filter(None, tracked):
        path = root / rel
        if not path.resolve().is_relative_to(root):
            raise CheckFailure("Tracked path escapes repository")
        if not path.is_file():
            continue
        if path.name == ".env" or (path.name.startswith(".env.") and not path.name.endswith(".example")):
            raise CheckFailure("Unapproved environment file tracked")
        data = path.read_bytes()
        if len(data) > 2_000_000 or b"\0" in data:
            continue
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            continue
        matches = secret_kinds(text)
        if matches:
            raise CheckFailure("Potential secret in " + rel + " (" + ",".join(matches) + "); value suppressed")
        secrets_scanned += 1
        paths.append(path)
    policy = json.loads((root / ".github/ci-policy.json").read_text())
    workflows = sorted((root / ".github/workflows").glob("*.yml")) + sorted((root / ".github/workflows").glob("*.yaml"))
    for path in workflows:
        issues = workflow_errors(read_yaml(path.read_text()), policy["approved_build_environments"], path.name)
        if issues:
            raise CheckFailure("Workflow policy failed: " + path.name + " (" + ",".join(issues) + ")")
    contract = validate_contract(read_yaml((root / "docs/contracts/openapi.yaml").read_text()))
    operations_path = root / "docs/contracts/operations.openapi.yaml"
    operations_contract = validate_contract(read_yaml(operations_path.read_text()))
    links = markdown_links(root, paths)
    event = {}
    event_path = os.environ.get("GITHUB_EVENT_PATH")
    if event_path:
        event = json.loads(Path(event_path).read_text())
    sha = subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD"], text=True).strip()
    return {
        "result": "PASS", "commit_sha": sha, "run_id": os.environ.get("GITHUB_RUN_ID"),
        "workflow_files": len(workflows), "text_files_secret_scanned": secrets_scanned,
        "secret_scan_scope": "bounded patterns, tracked UTF-8 text <= 2 MB; not a full security audit",
        "openapi": contract, "operational_openapi": operations_contract, "markdown": links,
        "context": describe_context(os.environ.get("GITHUB_EVENT_NAME", "local"), event),
        "real_fork_run": "PASS" if event.get("pull_request", {}).get("head", {}).get("repo", {}).get("fork") else "NOT RUN",
        "main_protection": "BLOCKED: administration unavailable to connector; no write attempted",
        "native_qa": "NOT RUN", "independent_review": "BLOCKED",
        "app_build": False, "deploy": False,
    }

if __name__ == "__main__":
    try:
        report = check_repository(Path(__file__).resolve().parents[2])
        print("GGOT_PUBLIC_CI_REPORT_BEGIN")
        print(json.dumps(report, sort_keys=True))
        print("GGOT_PUBLIC_CI_REPORT_END")
        summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
        if summary_path:
            with open(summary_path, "a") as summary:
                summary.write("# Public CI checks\n\n" + json.dumps(report, indent=2) + "\n")
    except CheckFailure as error:
        print(json.dumps({"result": "FAIL", "reason": str(error)}, sort_keys=True))
        sys.exit(1)
