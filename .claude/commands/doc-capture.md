---
description: Turn raw notes or source material into a grounded documentation decision and reviewed proposal.
---

# /doc-capture

Workflow policy version: `capture@1.0.0`.

For `$ARGUMENTS`, activate the `technical-documentation` skill and run the
CAPTURE → CURATE workflow.

1. Separate verified facts, assumptions, temporary details, gaps, and
   contradictions.
2. Build bounded discovery queries and find likely canonical documents.
3. Use `documentation-architect` to choose UPDATE, CREATE, SPLIT, MERGE, or
   NO_DOCUMENTATION.
4. If drafting is allowed, use `technical-writer`, then
   `documentation-reviewer` and the quality gates.
5. Return the decision, sources, proposal, review, and unresolved items.

Do not write to an external system. Present a diff or new-document preview and
request explicit approval for any external write.
