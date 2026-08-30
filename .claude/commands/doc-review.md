---
description: Review a technical document or proposal across factual, reader, structural, language, maintenance, and artifact dimensions.
---

# /doc-review

Workflow policy version: `review@1.0.0`.

For `$ARGUMENTS`, activate the `technical-documentation` skill and use
`documentation-reviewer`.

Return blocking, major, then minor findings. Every finding requires location,
problem, evidence, and recommended action. Distinguish absent evidence from an
incorrect fact. Include metadata, duplicate/canonical risk, and unresolved
visual or attachment markers.

Do not edit or publish unless the user explicitly requests a follow-up patch.
