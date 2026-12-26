from pathlib import Path
import csv
import json
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class CLITests(unittest.TestCase):
    def _run(self, *args):
        env = {"PYTHONPATH": str(ROOT / "src")}
        import os
        merged = os.environ.copy()
        merged.update(env)
        return subprocess.run(
            [sys.executable, "-m", "html_context_integrity_lab.cli", *args],
            cwd=ROOT, env=merged, text=True, capture_output=True, check=False,
        )

    def test_scan_writes_json_and_csv(self):
        fixture = ROOT / "examples" / "fixtures" / "channel_03_data_attribute.html"
        with tempfile.TemporaryDirectory() as directory:
            json_path = Path(directory) / "report.json"
            csv_path = Path(directory) / "findings.csv"
            result = self._run("scan", str(fixture), "--json-out", str(json_path), "--csv-out", str(csv_path))
            self.assertEqual(result.returncode, 0, result.stderr)
            payload = json.loads(json_path.read_text(encoding="utf-8"))
            self.assertEqual(payload["reports"][0]["finding_count"], 1)
            with csv_path.open(encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["channel"], "data_attributes")

    def test_fail_on_findings_returns_two(self):
        fixture = ROOT / "examples" / "fixtures" / "channel_01_css_content.html"
        result = self._run("scan", str(fixture), "--fail-on-findings")
        self.assertEqual(result.returncode, 2)

    def test_init_log_creates_headers(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "log.csv"
            result = self._run("init-log", str(path))
            self.assertEqual(result.returncode, 0, result.stderr)
            with path.open(encoding="utf-8", newline="") as handle:
                headers = next(csv.reader(handle))
            self.assertIn("tool_or_model", headers)
            self.assertIn("evidence_file", headers)


if __name__ == "__main__":
    unittest.main()
