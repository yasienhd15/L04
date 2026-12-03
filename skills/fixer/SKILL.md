---
name: fixer
description: Apply reviewed Python replacements from structured bug reports and verify syntax.
---

Read the docstrings and the bug report. Confirm the exact original fragment and supply a focused replacement. Apply each replacement exactly once and reject ambiguous matches. Preserve unrelated code. Keep the tests unchanged between runs.

The homework_fixer.py implementation applies the reviewed report entries and validates syntax.
