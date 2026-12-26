# Methodology and interpretation

## Research question

Do HTML processing components preserve, omit, or separately expose text from channels that are not ordinary visible body copy?

This repository addresses the **defensive inventory** stage: it identifies candidate strings in a local HTML file. It does not test remote models or prove that any downstream system consumes a string.

## Channel definitions

- `css_generated_content`: quoted `content:` values found in inline CSS or `<style>` blocks.
- `template_content`: text nested in an inert `<template>` element.
- `data_attributes`: values attached to custom `data-*` attributes.
- `image_alt_text`: alternative text on `<img>` elements. Alternative text is legitimate accessibility content; it is not automatically hidden or malicious.
- `noscript_content`: fallback text in `<noscript>`.
- `jsonld_description`: string values under a `description` key in JSON-LD scripts.
- `meta_descriptions`: standard and Open Graph description metadata.

## Evidence levels

Use these labels in notes:

1. **Static presence** — this scanner found a value in the specified source channel.
2. **Extractor behavior** — a named, versioned extraction tool returned or omitted the value. Preserve its exact output and configuration.
3. **Model behavior** — a named, versioned model received a controlled source and produced a recorded response. This requires explicit permission and a reproducible test design.
4. **Impact** — a realistic, demonstrated consequence was established without causing harm.

Do not skip from level 1 to level 3 or 4. A scanner finding is not a model vulnerability.

## Reproducibility fields

Record the source checksum, date/time in UTC, extractor or model name and version, prompt or query (where permitted), exact output, run count, screenshots or raw files, and any uncertainty. Avoid paraphrasing the observed answer when verbatim evidence can be safely retained.

## Defensive recommendations

- Preserve source provenance and channel information during extraction.
- Keep body text distinct from metadata, accessibility labels, executable code, and inert template content.
- Mark third-party page content as untrusted input.
- Avoid silently merging all text sources into one authoritative prose block.
- Where practical, show an evidence location or source-channel label to the downstream model and user.
- Use a consistent extraction policy and test it with benign fixtures.
