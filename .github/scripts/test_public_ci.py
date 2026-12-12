"""Synthetic regression cases; no real secrets, fork or app build."""
import json
from pathlib import Path
import tempfile
import unittest
from public_ci import CheckFailure, describe_context, markdown_links, read_yaml, secret_kinds, validate_contract, workflow_errors

def valid_workflow():
    return {
        "on": {"pull_request": None}, "permissions": {"contents": "read"},
        "jobs": {"checks": {"runs-on": "ubuntu-24.04", "steps": [{
            "uses": "actions/checkout@" + "a" * 40,
            "with": {"persist-credentials": False, "ref": "b" * 40}
        }]}}
    }

class PublicCIRegressions(unittest.TestCase):
    def test_safe_workflow_is_allowed(self):
        self.assertEqual(workflow_errors(valid_workflow()), [])

    def test_action_tag_is_rejected(self):
        data = valid_workflow()
        data["jobs"]["checks"]["steps"][0]["uses"] = "actions/checkout@v6"
        self.assertIn("ACTION_NOT_SHA_PINNED", workflow_errors(data))

    def test_write_permission_is_rejected(self):
        data = valid_workflow()
        data["jobs"]["checks"]["permissions"] = {"contents": "write"}
        self.assertIn("JOB_PERMISSIONS", workflow_errors(data))

    def test_privileged_pr_trigger_is_rejected(self):
        data = valid_workflow()
        data["on"] = {"pull_request_target": None}
        self.assertIn("UNSAFE_TRIGGER", workflow_errors(data))

    def test_checkout_credentials_are_not_persisted(self):
        data = valid_workflow()
        data["jobs"]["checks"]["steps"][0]["with"]["persist-credentials"] = True
        self.assertIn("CHECKOUT_PERSISTS_CREDENTIALS", workflow_errors(data))

    def test_mutable_source_ref_is_rejected(self):
        data = valid_workflow()
        data["jobs"]["checks"]["steps"][0]["with"]["ref"] = "main"
        self.assertIn("CHECKOUT_REF_NOT_IMMUTABLE", workflow_errors(data))

    def test_automatic_secret_reference_is_rejected(self):
        data = valid_workflow()
        data["jobs"]["checks"]["env"] = {"TOKEN": "$" + "{{ sec" + "rets.TEST_VALUE }}"}
        self.assertIn("SECRETS_REQUIRE_APPROVED_MANUAL_ENVIRONMENT", workflow_errors(data))

    def test_workflow_level_secret_reference_is_rejected(self):
        data = valid_workflow()
        data["env"] = {"TOKEN": "$" + "{{ sec" + "rets.TEST_VALUE }}"}
        self.assertIn("GLOBAL_SECRET_REFERENCE_NOT_ALLOWED", workflow_errors(data))

    def test_automatic_build_is_rejected(self):
        data = valid_workflow()
        data["jobs"]["checks"]["steps"].append({"run": "flutter build apk"})
        self.assertIn("BUILD_REQUIRES_APPROVED_MANUAL_ENVIRONMENT", workflow_errors(data))

    def test_manual_build_still_needs_approved_environment(self):
        data = valid_workflow()
        data["on"] = {"workflow_dispatch": None}
        data["jobs"]["checks"]["steps"].append({"run": "flutter build apk"})
        self.assertIn("BUILD_REQUIRES_APPROVED_MANUAL_ENVIRONMENT", workflow_errors(data))

    def test_untrusted_context_is_rejected_inside_script(self):
        data = valid_workflow()
        data["jobs"]["checks"]["steps"].append({"run": "echo $" + "{{ github.event.pull_request.title }}"})
        self.assertIn("UNTRUSTED_CONTEXT_IN_SCRIPT", workflow_errors(data))

    def test_self_hosted_runner_is_rejected(self):
        data = valid_workflow()
        data["jobs"]["checks"]["runs-on"] = "self-hosted"
        self.assertIn("RUNNER_NOT_APPROVED", workflow_errors(data))

    def test_duplicate_yaml_key_is_rejected(self):
        with self.assertRaises(CheckFailure):
            read_yaml("on:\n  pull_request:\non:\n  workflow_dispatch:\n")

    def test_yaml_on_key_is_preserved(self):
        self.assertIn("on", read_yaml("on:\n  pull_request:\npermissions:\n  contents: read\n"))

    def test_synthetic_secret_is_detected(self):
        synthetic = "gh" + "p_" + "A" * 36
        self.assertIn("github-token", secret_kinds(synthetic))

    def test_missing_reference_fails_contract(self):
        spec = {"openapi": "3.1.0", "info": {"title": "Synthetic", "version": "0"},
                "paths": {}, "components": {"schemas": {"Example": {"$ref": "#/components/schemas/Missing"}}}}
        with self.assertRaises(CheckFailure):
            validate_contract(spec)

    def test_external_reference_is_blocked_before_network(self):
        spec = {"openapi": "3.1.0", "info": {"title": "Synthetic", "version": "0"},
                "paths": {}, "components": {"schemas": {"Example": {"$ref": "https://invalid.example/schema"}}}}
        with self.assertRaises(CheckFailure):
            validate_contract(spec)

    def test_missing_response_contract_is_rejected(self):
        spec = {"openapi": "3.1.0", "info": {"title": "Synthetic", "version": "0"},
                "paths": {"/synthetic": {"get": {"operationId": "synthetic"}}}}
        with self.assertRaises(CheckFailure):
            validate_contract(spec)

    def test_invalid_openapi_info_type_is_rejected(self):
        spec = {"openapi": "3.1.0", "info": {"title": "Synthetic", "version": 123}, "paths": {}}
        with self.assertRaises(CheckFailure):
            validate_contract(spec)

    def test_missing_markdown_target_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            page = root / "README.md"
            page.write_text("[missing](absent.md)\n")
            with self.assertRaises(CheckFailure):
                markdown_links(root, [page])

    def test_synthetic_fork_does_not_enable_privileged_operations(self):
        fixture = {"pull_request": {"head": {"repo": {"fork": True}}}}
        context = describe_context("pull_request", fixture)
        self.assertTrue(context["pull_request_fork"])
        self.assertFalse(context["privileged_operations_enabled"])
        data = valid_workflow()
        data["jobs"]["checks"]["permissions"] = {"contents": "write"}
        self.assertIn("JOB_PERMISSIONS", workflow_errors(data))


class NativeQaPolicyTests(unittest.TestCase):
    def workflow(self):
        return {
            "on": "workflow_dispatch",
            "permissions": {"contents": "read"},
            "jobs": {
                "ios": {
                    "runs-on": "macos-15",
                    "environment": "m1-native-qa",
                    "if": "github.ref == 'refs/heads/main' && vars.M1_NATIVE_QA_ENABLED == 'true'",
                    "steps": [{"run": "bash .github/scripts/m1_native_smoke.sh ios"}],
                },
            },
        }

    def test_native_qa_allows_only_the_manual_protected_workflow(self):
        self.assertEqual(workflow_errors(self.workflow(), workflow_path="m1-native-smoke.yml"), [])
        errors = workflow_errors(self.workflow(), workflow_path="other.yml")
        self.assertIn("RUNNER_NOT_APPROVED", errors)
        self.assertIn("NATIVE_SMOKE_REQUIRES_PROTECTED_JOB", errors)

    def test_native_qa_cannot_use_pr_or_remove_the_admin_switch(self):
        workflow = self.workflow()
        workflow["on"] = "pull_request"
        self.assertIn("NATIVE_QA_REQUIRES_MANUAL_PROTECTED_MAIN",
                      workflow_errors(workflow, workflow_path="m1-native-smoke.yml"))
        workflow = self.workflow()
        del workflow["jobs"]["ios"]["if"]
        self.assertIn("NATIVE_QA_REQUIRES_MANUAL_PROTECTED_MAIN",
                      workflow_errors(workflow, workflow_path="m1-native-smoke.yml"))

if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(PublicCIRegressions)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    report = {"tests": result.testsRun, "failures": len(result.failures), "errors": len(result.errors),
              "synthetic_fork_policy_regression": True, "real_fork_pr": "NOT RUN"}
    print("GGOT_PUBLIC_CI_TESTS " + json.dumps(report, sort_keys=True))
    if not result.wasSuccessful():
        raise SystemExit(1)
