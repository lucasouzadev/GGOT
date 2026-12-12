"""Read public GitHub branch/rules metadata without authentication or mutation."""
import json
import os
import urllib.error
import urllib.request

BASE = "https://api.github.com/repos/lucasouzadev/GGOT"
observations = {}
for key, route in (
    ("branch", "/branches/main"),
    ("rulesets", "/rulesets?includes_parents=true"),
    ("effective_rules", "/rules/branches/main"),
):
    request = urllib.request.Request(BASE + route, headers={
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2026-03-10",
        "User-Agent": "GGOT-public-ci-audit",
    })
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            data = json.load(response)
        if key == "branch":
            observations[key] = {"http": 200, "protected": data.get("protected")}
        elif key == "rulesets":
            observations[key] = {"http": 200, "count": len(data)}
        else:
            observations[key] = {"http": 200, "rules": [
                {"type": rule.get("type"), "ruleset_source_type": rule.get("ruleset_source_type")}
                for rule in data
            ]}
    except urllib.error.HTTPError as error:
        observations[key] = {"http": error.code, "status": "BLOCKED"}
    except (urllib.error.URLError, TimeoutError, ValueError):
        observations[key] = {"status": "BLOCKED", "reason": "Public metadata request unavailable"}
report = {
    "run_id": os.environ.get("GITHUB_RUN_ID"),
    "authentication_used": False, "mutation_attempted": False, "protection_applied": False,
    "observations": observations,
    "administrative_protection": "BLOCKED: connector lacks administration; proposal not applied",
}
print("GGOT_MAIN_RULES_AUDIT " + json.dumps(report, sort_keys=True))
with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as summary:
    summary.write("\n# Public main metadata audit\n\n" + json.dumps(report, indent=2) + "\n")
