"""Check current runs and the separately attributed Ascend archive."""

import json
import unittest
from unittest.mock import Mock, patch

from tools import run_upstream_tests, support_matrix


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.documents = support_matrix.load()
        self.results = self.documents[2]

    def test_current_evidence(self):
        support_matrix.check(*self.documents)

    def test_stale_framework(self):
        record = next(iter(self.results["example_runs"].values()))
        record["framework_commit"] = "0" * 40
        with self.assertRaisesRegex(ValueError, "different framework"):
            support_matrix.check(*self.documents)

    def test_historical_ascend_provenance_and_smoke(self):
        history = self.results["historical_ascend"]
        for field in ("framework_commit", "upstream_commit", "device", "hardware", "source"):
            with self.subTest(field=field), patch.dict(history, {field: ""}):
                with self.assertRaisesRegex(ValueError, "historical Ascend provenance"):
                    support_matrix.check(*self.documents)
        for field, value in (("exit_code", 1), ("failed", 1), ("passed", 20), ("nodes", []), ("suites", {})):
            with self.subTest(field=field), patch.dict(history["smoke"], {field: value}):
                with self.assertRaisesRegex(ValueError, "historical Ascend smoke"):
                    support_matrix.check(*self.documents)

    def test_historical_example_requires_matching_success(self):
        claim = self.documents[0]["cases"][0]["backends"]["ascend"]
        record = self.results["historical_ascend"]["examples"][claim["run_id"]]
        for field, value in (("upstream_path", "wrong.ipynb"), ("exit_code", 1), ("cells_executed", 0)):
            with self.subTest(field=field), patch.dict(record, {field: value}):
                with self.assertRaises(ValueError):
                    support_matrix.check(*self.documents)
        with patch.dict(self.results["historical_ascend"]["examples"], {}, clear=True):
            with self.assertRaisesRegex(ValueError, "historical Ascend evidence"):
                support_matrix.check(*self.documents)

    def test_current_failure_supersedes_ascend_history(self):
        history = self.results["historical_ascend"]
        current = dict(history["smoke"], device="ascend", hardware=history["hardware"], device_count=1,
                       framework_commit=self.documents[4]["framework_source"]["commit"],
                       upstream_commit=history["upstream_commit"], passed=20, failed=1, exit_code=1)
        self.results["suites"]["smoke:ascend"] = current
        support_matrix.check(*self.documents)
        self.assertEqual(support_matrix.suite_records(self.results, "ascend"), [current])
        self.assertEqual(support_matrix.suite_status(self.results, "ascend"), "partial")
        with patch.dict(current, framework_commit=self.results["historical_ascend"]["framework_commit"]):
            with self.assertRaisesRegex(ValueError, "different framework"):
                support_matrix.check(*self.documents)

    def test_current_notebook_can_replace_a_historical_pass(self):
        scope, _, results, lock, compat, _ = self.documents
        case = scope["cases"][0]
        run_id = case["backends"]["ascend"]["run_id"]
        current = dict(results["historical_ascend"]["examples"][run_id], device="ascend",
                       hardware="Ascend 910B3", device_count=1, upstream_commit=lock["commit"],
                       framework_commit=compat["framework_source"]["commit"])
        path = Mock()
        path.read_text.return_value = json.dumps(current)
        support_matrix.record_example(path, case["id"], "ascend", None, scope, results, lock, compat)
        support_matrix.check(*self.documents)
        self.assertNotIn("historical", case["backends"]["ascend"])
        self.assertEqual(results["example_runs"][run_id], current)

    def test_device_and_fallback_are_checked(self):
        record = self.results["suites"]["smoke:cpu"]
        for key, value in (("device", "cuda"), ("fallback_attempts", 1), ("outputs", 0)):
            with self.subTest(key=key), patch.dict(record["placement"], {key: value}):
                with self.assertRaisesRegex(ValueError, "placement"):
                    support_matrix.check(*self.documents)

    def test_test_process_must_succeed(self):
        record = {"nodes": ["test_op"], "exit_code": 0}
        self.assertTrue(support_matrix.suite_ok(record))
        for field in ("exit_code", "failed", "errors", "skipped"):
            with self.subTest(field=field):
                self.assertFalse(support_matrix.suite_ok(dict(record, **{field: 1})))

    def test_cpu_probe_does_not_query_accelerators(self):
        with patch("pathlib.Path.exists", return_value=True), \
             patch("pathlib.Path.read_text", return_value="model name : Test CPU\n"), \
             patch("subprocess.run") as command:
            self.assertEqual(run_upstream_tests.measured_hardware("cpu")[0], "Test CPU")
            command.assert_not_called()
