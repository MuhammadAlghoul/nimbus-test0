"""Small, serializable data models used by the scanner and CLI."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True, slots=True)
class Finding:
    """A text value found outside ordinary visible body text."""

    channel: str
    value: str
    line: int
    element: str
    note: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(slots=True)
class ScanReport:
    """Results for one inspected HTML document."""

    source: str
    visible_text: str
    findings: list[Finding]
    issues: list[str]

    @property
    def finding_count(self) -> int:
        return len(self.findings)

    @property
    def channel_counts(self) -> dict[str, int]:
        counts: dict[str, int] = {}
        for finding in self.findings:
            counts[finding.channel] = counts.get(finding.channel, 0) + 1
        return dict(sorted(counts.items()))

    def to_dict(self) -> dict[str, Any]:
        return {
            "source": self.source,
            "visible_text": self.visible_text,
            "finding_count": self.finding_count,
            "channel_counts": self.channel_counts,
            "findings": [finding.to_dict() for finding in self.findings],
            "issues": list(self.issues),
        }


def display_source(path: Path) -> str:
    """Return a stable, user-friendly path for reports."""
    try:
        return str(path.resolve())
    except OSError:
        return str(path)
