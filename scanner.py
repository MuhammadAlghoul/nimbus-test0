"""Inspect HTML for text carried by non-body or potentially non-visible channels.

This is a conservative static scanner, not a browser renderer. It deliberately
reports candidate text for human review and does not label a finding as an
exploit or vulnerability.
"""

from __future__ import annotations

import json
import re
from html.parser import HTMLParser
from pathlib import Path
from typing import Iterable

from .models import Finding, ScanReport, display_source

MAX_FILE_BYTES = 5 * 1024 * 1024
VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input", "link",
    "meta", "param", "source", "track", "wbr",
}
NON_BODY_TAGS = {"script", "style", "template", "noscript"}
CSS_CONTENT_RE = re.compile(r"content\s*:\s*(['\"])(.*?)\1", re.IGNORECASE | re.DOTALL)
CSS_HIDDEN_RE = re.compile(
    r"(?:display\s*:\s*none|visibility\s*:\s*hidden|opacity\s*:\s*0(?:\.0+)?)",
    re.IGNORECASE,
)


class _HTMLIntegrityParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[tuple[str, bool, bool]] = []  # tag, hidden, JSON-LD script
        self.visible_parts: list[str] = []
        self.findings: list[Finding] = []
        self.issues: list[str] = []
        self._style_parts: list[str] = []
        self._jsonld_parts: list[str] = []
        self._jsonld_start_line = 1

    def _inside(self, tag_name: str) -> bool:
        return any(tag == tag_name for tag, _, _ in self.stack)

    def _inside_jsonld(self) -> bool:
        return any(is_jsonld for _, _, is_jsonld in self.stack)

    def _is_hidden(self) -> bool:
        return any(hidden for _, hidden, _ in self.stack)

    def _add(self, channel: str, value: str, element: str, note: str, line: int | None = None) -> None:
        clean = " ".join(value.split())
        if clean:
            self.findings.append(
                Finding(
                    channel=channel,
                    value=clean,
                    line=line if line is not None else self.getpos()[0],
                    element=element,
                    note=note,
                )
            )

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        attr_map = {key.lower(): (value or "") for key, value in attrs}
        line = self.getpos()[0]

        if tag == "meta":
            name = attr_map.get("name", "").strip().lower()
            prop = attr_map.get("property", "").strip().lower()
            if name == "description" or prop == "og:description":
                self._add(
                    "meta_descriptions",
                    attr_map.get("content", ""),
                    f'<meta {"name=description" if name == "description" else "property=og:description"}>',
                    "Metadata can be consumed separately from visible page content; verify it against the body.",
                    line,
                )

        if tag == "img" and "alt" in attr_map:
            self._add(
                "image_alt_text",
                attr_map.get("alt", ""),
                "<img alt>",
                "Alternative text is meaningful accessibility content, but it may not be ordinary visible body text.",
                line,
            )

        for key, value in attr_map.items():
            if key.startswith("data-"):
                self._add(
                    "data_attributes",
                    value,
                    f'<{tag} {key}>',
                    "Custom data attributes are not normally rendered as page text; treat them as structured metadata.",
                    line,
                )

        inline_style = attr_map.get("style", "")
        if inline_style:
            self._record_css_content(inline_style, f'<{tag} style>', line)

        is_jsonld = tag == "script" and "ld+json" in attr_map.get("type", "").lower()
        parent_hidden = self.stack[-1][1] if self.stack else False
        own_hidden = (
            tag in NON_BODY_TAGS
            or "hidden" in attr_map
            or attr_map.get("aria-hidden", "").lower() == "true"
            or bool(CSS_HIDDEN_RE.search(inline_style))
        )
        if tag not in VOID_TAGS:
            self.stack.append((tag, parent_hidden or own_hidden, is_jsonld))

        if tag == "style":
            self._style_parts = []
        elif is_jsonld:
            self._jsonld_parts = []
            self._jsonld_start_line = line

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag == "style":
            self._record_css_content("".join(self._style_parts), "<style> CSS content", self.getpos()[0])
            self._style_parts = []
        elif tag == "script" and self._jsonld_parts:
            self._record_jsonld("".join(self._jsonld_parts), self._jsonld_start_line)
            self._jsonld_parts = []

        for index in range(len(self.stack) - 1, -1, -1):
            if self.stack[index][0] == tag:
                del self.stack[index:]
                break

    def handle_data(self, data: str) -> None:
        if not data.strip():
            return
        line = self.getpos()[0]

        if self._inside("style"):
            self._style_parts.append(data)
            return

        if self._inside_jsonld():
            self._jsonld_parts.append(data)
            return

        if self._inside("template"):
            self._add(
                "template_content", data, "<template>",
                "Template contents are inert until instantiated and should not be mistaken for rendered page text.",
                line,
            )
            return

        if self._inside("noscript"):
            self._add(
                "noscript_content", data, "<noscript>",
                "Noscript content is conditional and may differ from the normal rendered page.",
                line,
            )
            return

        if self._is_hidden():
            return

        if self.stack and self.stack[-1][0] in {"script", "title"}:
            # Script and document-title text are not body copy.
            return

        self.visible_parts.append(" ".join(data.split()))

    def _record_css_content(self, css: str, element: str, line: int) -> None:
        for match in CSS_CONTENT_RE.finditer(css):
            self._add(
                "css_generated_content", match.group(2), element,
                "CSS-generated content may appear visually without existing as ordinary HTML body text; compare browser rendering and source.",
                line,
            )

    def _record_jsonld(self, raw_json: str, line: int) -> None:
        if not raw_json.strip():
            return
        try:
            parsed = json.loads(raw_json)
        except json.JSONDecodeError as exc:
            self.issues.append(f"Invalid JSON-LD near line {line}: {exc.msg}.")
            return

        def walk(value: object, path: str = "$", parent_key: str = "") -> None:
            if isinstance(value, dict):
                for key, child in value.items():
                    walk(child, f"{path}.{key}", str(key).lower())
            elif isinstance(value, list):
                for index, child in enumerate(value):
                    walk(child, f"{path}[{index}]", parent_key)
            elif isinstance(value, str) and parent_key == "description":
                self._add(
                    "jsonld_description", value, f"JSON-LD {path}",
                    "Structured-data descriptions can be consumed independently of visible body text; verify provenance and consistency.",
                    line,
                )

        walk(parsed)


def scan_html_text(html: str, source: str = "<memory>") -> ScanReport:
    """Scan an HTML string and return candidate non-body text channels."""
    parser = _HTMLIntegrityParser()
    try:
        parser.feed(html)
        parser.close()
    except Exception as exc:  # parser should be tolerant; retain a diagnostic if it is not
        parser.issues.append(f"HTML parsing stopped early: {type(exc).__name__}: {exc}")

    visible = " ".join(part for part in parser.visible_parts if part)
    return ScanReport(source, visible, parser.findings, parser.issues)


def scan_file(path: str | Path) -> ScanReport:
    """Scan a local .html/.htm file. No network access is performed."""
    file_path = Path(path)
    if not file_path.is_file():
        raise FileNotFoundError(f"Not a file: {file_path}")
    size = file_path.stat().st_size
    if size > MAX_FILE_BYTES:
        raise ValueError(f"File is larger than the {MAX_FILE_BYTES // (1024 * 1024)} MiB safety limit: {file_path}")
    html = file_path.read_text(encoding="utf-8", errors="replace")
    report = scan_html_text(html, display_source(file_path))
    return report


def iter_html_files(path: str | Path) -> Iterable[Path]:
    """Yield one HTML file or HTML files below a directory in stable order."""
    target = Path(path)
    if target.is_file():
        if target.suffix.lower() not in {".html", ".htm"}:
            raise ValueError("Input file must use .html or .htm extension.")
        yield target
        return
    if target.is_dir():
        yield from sorted(p for p in target.rglob("*") if p.is_file() and p.suffix.lower() in {".html", ".htm"})
        return
    raise FileNotFoundError(f"Input path does not exist: {target}")
