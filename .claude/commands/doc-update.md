---
description: Propose a source-grounded section-level patch to an existing technical document.
---

# /doc-update

Workflow policy version: `update@1.0.0`.

For `$ARGUMENTS`, activate the `technical-documentation` skill and run UPDATE.

Read the target, exact version when available, metadata, hierarchy, canonical
sources, and only the bounded related documents needed for the request. Use
`documentation-architect` to confirm the target, then `technical-writer` to
produce patch operations. Use `documentation-reviewer` and `/doc-verify` before
presenting the diff.

Preserve unrelated sections. A version conflict, contradiction, blocking
review issue, or missing approval stops the workflow. External update and
post-check require separate explicit approval.
