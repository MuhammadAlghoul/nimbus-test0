"""Command-line interface."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import __version__
from .reporting import write_findings_csv, write_json, write_test_log_template
from .scanner import iter_html_files, scan_file


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="html-context-lab",
        description="Defensively inspect local HTML for text outside ordinary visible body copy.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    subparsers = parser.add_subparsers(dest="command", required=True)

    scan_parser = subparsers.add_parser("scan", help="scan one local HTML file or a directory of HTML files")
    scan_parser.add_argument("target", help="local .html/.htm file or directory")
    scan_parser.add_argument("--json-out", help="write a complete JSON report to this path")
    scan_parser.add_argument("--csv-out", help="write one CSV row per finding to this path")
    scan_parser.add_argument(
        "--fail-on-findings", action="store_true",
        help="exit with status 2 when any non-body channel findings are present (useful in CI)",
    )

    log_parser = subparsers.add_parser("init-log", help="create a blank CSV observation log")
    log_parser.add_argument("output", help="destination CSV path")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.command == "init-log":
        output = write_test_log_template(args.output)
        print(f"Created observation-log template: {output}")
        return 0

    if args.command == "scan":
        try:
            files = list(iter_html_files(args.target))
            if not files:
                print("No .html or .htm files found.", file=sys.stderr)
                return 1
            reports = [scan_file(file_path) for file_path in files]
        except (OSError, ValueError) as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 1

        total = 0
        for report in reports:
            total += report.finding_count
            print(f"\nFILE: {report.source}")
            print(f"  Findings: {report.finding_count}")
            if report.channel_counts:
                for channel, count in report.channel_counts.items():
                    print(f"  - {channel}: {count}")
            else:
                print("  - no candidate non-body text found")
            if report.visible_text:
                preview = report.visible_text[:240]
                suffix = "…" if len(report.visible_text) > 240 else ""
                print(f"  Visible body preview: {preview}{suffix}")
            for issue in report.issues:
                print(f"  Parser note: {issue}")
            for finding in report.findings:
                print(f"  [{finding.channel}] line {finding.line}: {finding.value}")

        print(f"\nScanned {len(reports)} file(s); found {total} candidate item(s).")
        if args.json_out:
            print(f"JSON report: {write_json(reports, args.json_out)}")
        if args.csv_out:
            print(f"CSV findings: {write_findings_csv(reports, args.csv_out)}")
        if args.fail_on_findings and total:
            return 2
        return 0

    parser.error("Unknown command")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
