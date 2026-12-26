# Contributing

1. Keep fixtures harmless, synthetic, and visibly labelled as local lab material.
2. Do not add pages or scripts intended to mislead real users or developers.
3. Add a unit test for each new detection rule.
4. Keep the scanner dependency-free unless a strong reason is documented.
5. Document parser limitations and avoid claiming that static findings prove downstream model behavior.
6. Run `python -m unittest discover -s tests -v` before submitting changes.
