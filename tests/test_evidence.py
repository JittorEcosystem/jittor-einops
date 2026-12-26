"""Reject stale and wrong-device records before publishing support pages."""

import unittest
from unittest.mock import patch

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
