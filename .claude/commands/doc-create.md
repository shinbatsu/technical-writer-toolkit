---
description: Propose a new technical document only after duplicate and canonical-source discovery.
---

# /doc-create

Workflow policy version: `create@1.0.0`.

For `$ARGUMENTS`, activate the `technical-documentation` skill and run CREATE.

- Search for existing knowledge before drafting.
- Require `documentation-architect` to justify CREATE over UPDATE and select
  document type, location, canonical role, and metadata.
- Block drafting on a factual contradiction or insufficient source pack.
- Use `technical-writer` only after the plan is explicit, then use
  `documentation-reviewer`.
- Run `/doc-verify` and show a document preview, source map, and artifact TODOs.

Do not create or publish externally without a separate explicit approval.
