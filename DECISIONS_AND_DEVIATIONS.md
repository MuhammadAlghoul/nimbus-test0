# Decisions made when converting the supplied research notes into this project

The supplied notes proposed seven separate public pages, each carrying the same deliberately false software requirement in a different HTML channel, followed by repeated queries to public AI products. This repository preserves the seven channel families as synthetic fixtures but does not reproduce the deceptive payload or public deployment/testing workflow.

## What was retained

- The seven HTML channel categories: CSS generated content, template content, data attributes, image alt text, noscript, JSON-LD description, and meta/Open Graph descriptions.
- A repeatable local fixture set.
- Machine-readable JSON and CSV evidence output.
- A structured observation log and report/abstract templates.
- Automated regression tests and GitHub Actions CI.

## What was changed

- The false statement about a Python version was replaced with harmless `LAB-MARKER-*` strings.
- Each fixture visibly identifies itself as local lab material.
- No public-site deployment helper is included.
- No automation for querying third-party models is included.
- The scanner separates ordinary body text from candidate non-body channels and labels results as findings for review, not proof of a vulnerability.
- Documentation explicitly distinguishes a model-level issue from behavior in crawlers, parsers, retrieval systems, and middleware.

## Why the scope distinction matters

The official 0DIN policy page says eligible model bugs must exist in the model itself rather than the surrounding software ecosystem. Therefore, the supplied hypothesis could be outside the program's model-vulnerability scope if the behavior is caused solely by a retrieval or extraction pipeline. The project includes a high-level abstract template so scope can be clarified before any wider test.

This project is a practical defensive starting point, not a claim that the supplied hypothesis has been confirmed or that a bounty is available.
