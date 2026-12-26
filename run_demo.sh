#!/usr/bin/env sh
set -eu
cd "$(dirname "$0")"
mkdir -p reports
PYTHONPATH=src python -m html_context_integrity_lab.cli scan examples/fixtures --json-out reports/sample.json --csv-out reports/findings.csv
