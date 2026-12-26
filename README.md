# HTML Context Integrity Lab

A small, dependency-free **defensive** tool for identifying text carried by HTML channels that may not appear in ordinary visible page copy. It is designed for local inspection, parser testing, and documenting content-integrity observations.

> **Safety and scope:** This repository is a local lab. Its fixtures contain only harmless `LAB-MARKER-*` strings. It does not create misleading technical instructions, deploy pages, contact model providers, automate tests against third-party services, or claim that a parser difference is a model vulnerability.

## What it checks

The scanner identifies candidate text in seven channel families:

| Channel | What is inspected |
|---|---|
| CSS generated content | Quoted CSS `content:` declarations in `<style>` blocks and inline style attributes |
| Template content | Text inside `<template>` elements |
| Data attributes | Values of `data-*` attributes |
| Image alternative text | `alt` values on `<img>` elements |
| Noscript content | Text inside `<noscript>` elements |
| JSON-LD descriptions | `description` strings inside `application/ld+json` scripts |
| Meta descriptions | `name="description"` and `og:description` values |

It also creates a best-effort preview of ordinary body text, omitting common non-body and explicitly hidden regions.

## Requirements

- Python 3.10 or newer
- No third-party Python dependencies
- No API keys, cloud account, browser automation, or network access

## Run it immediately

From the repository root:

```bash
python -m venv .venv
```

Activate the environment, then install the project in editable mode:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate

python -m pip install -e .
```

Scan the bundled sample pages:

```bash
html-context-lab scan examples/fixtures --json-out reports/sample.json --csv-out reports/findings.csv
```

You can also run it without installing the command:

```bash
PYTHONPATH=src python -m html_context_integrity_lab.cli scan examples/fixtures
```

On Windows PowerShell, use `$env:PYTHONPATH = "src"` before the second command.

Create a blank observation log:

```bash
html-context-lab init-log reports/observations.csv
```

Run the automated tests:

```bash
python -m unittest discover -s tests -v
```

## Example output

```text
FILE: .../channel_03_data_attribute.html
  Findings: 1
  - data_attributes: 1
  Visible body preview: LOCAL LAB FIXTURE — NOT PRODUCT DOCUMENTATION This page exists only to test defensive HTML inspection. Visible section.
  [data_attributes] line 6: LAB-MARKER-DATA-ATTRIBUTE-ONLY
```

## Reading results correctly

A finding means only that a value exists in a channel that deserves review. It does **not** prove that:

- a browser displays the value;
- a crawler, search engine, retrieval system, or AI model consumes it;
- a model treats it as authoritative;
- a false or harmful answer resulted;
- a vulnerability exists or qualifies for a bounty.

For any real research, distinguish the model from the surrounding retrieval/extraction pipeline. Use systems and content you own or have explicit permission to test, keep data synthetic, preserve exact evidence, and ask the program for scope confirmation before expanding testing.

## Known limitations

This is a static scanner, not a standards-complete browser. It does not execute JavaScript, load external stylesheets, calculate computed CSS, evaluate responsive media queries, render pseudo-elements, or reproduce the behavior of every HTML parser. It may miss CSS escapes, complex selectors, malformed markup edge cases, and descriptions nested in unusual JSON-LD structures. Treat results as leads for manual review.

## Project structure

```text
src/html_context_integrity_lab/   scanner, data models, CLI, report writers
examples/fixtures/                seven safe, synthetic HTML fixtures
tests/                            automated tests
reports/                           placeholder for generated reports
docs/                              methodology, protocol, and report templates
.github/workflows/                 continuous-integration test workflow
```

## License

MIT. See [LICENSE](LICENSE).
