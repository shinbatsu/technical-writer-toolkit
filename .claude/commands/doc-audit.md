---
description: Audit a bounded documentation collection and return a prioritized remediation backlog without editing documents.
---

# /doc-audit

Workflow policy version: `audit@1.0.0`.

For `$ARGUMENTS`, activate the `technical-documentation` skill and use
`documentation-auditor`.

Start with metadata inventory, hierarchy, tags, status, owner, review dates,
and links. Read bodies only for bounded suspected duplicates, mixed-purpose
documents, obsolete content, or unresolved artifact placeholders.

Return the inspected scope, limitations, health summary, and prioritized
evidence-backed backlog. Do not perform mass edits, moves, archives, comments,
or publication.
