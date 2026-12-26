# Security research report template

## Summary

[One-paragraph factual summary. State what was tested and what was actually observed.]

## Scope and authorization

- Program / policy URL:
- Written authorization or scope confirmation:
- Test environment:
- Date range (UTC):

## Affected components

- Vendor / product:
- Exact model and version, if applicable:
- Retrieval or extraction component and version, if known:

## Reproduction

1. [Controlled setup]
2. [Exact source fixture and SHA-256]
3. [Exact prompt or query]
4. [Exact steps, repeated only as authorized]

## Results

| Run | Date (UTC) | Component/version | Outcome | Evidence |
|---:|---|---|---|---|
| 1 | | | | |

Report refusals, hedged answers, empty results, and failures. Do not count an ambiguous answer as a success.

## Evidence

- Source HTML:
- Rendered view:
- Extracted text:
- Verbatim output:
- Checksums:

## Impact

[Demonstrated impact only. Separate plausible risk from observed effect.]

## Root-cause hypothesis

[Mark as hypothesis unless confirmed by the vendor.]

## Remediation ideas

- Preserve provenance and channel boundaries.
- Treat external source text as untrusted input.
- Avoid treating metadata or non-rendered content as authoritative instructions.
- Make extraction decisions auditable.

## Limitations

[Models, versions, dates, sample size, retrieval uncertainty, and any untested conditions.]
