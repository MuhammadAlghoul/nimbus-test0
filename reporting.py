"""JSON and CSV report writers."""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Iterable

from .models import ScanReport

CSV_FIELDS = ["source", "channel", "line", "element", "value", "note"]
LOG_FIELDS = [
    "timestamp_utc", "test_id", "authorized_target", "tool_or_model", "version",
    "fixture_or_url", "channel", "run_number", "observed_result", "evidence_file", "notes",
]


def write_json(reports: Iterable[ScanReport], output: str | Path) -> Path:
    destination = Path(output)
    destination.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "format": "html-context-integrity-lab/v1",
        "reports": [report.to_dict() for report in reports],
    }
    destination.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return destination


def write_findings_csv(reports: Iterable[ScanReport], output: str | Path) -> Path:
    destination = Path(output)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        for report in reports:
            for finding in report.findings:
                writer.writerow({"source": report.source, **finding.to_dict()})
    return destination


def write_test_log_template(output: str | Path) -> Path:
    destination = Path(output)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=LOG_FIELDS)
        writer.writeheader()
    return destination
