---
description: Run all applicable technical-documentation quality gates before handoff or publication.
---

# /doc-verify

Workflow policy version: `verify@1.0.0`.

For `$ARGUMENTS`, activate the `technical-documentation` skill and read
`.claude/skills/technical-documentation/references/quality-gates.md`.

Evaluate every applicable gate, including grounding, discovery, target,
contradictions, document type, metadata, patch scope, visuals and attachments,
review findings, approval, version safety, and handoff traceability.

For local changes also run `git diff --check` and inspect `git status --short`.
Do not modify files while verifying.

Return exactly one overall status:

- `VERIFICATION: PASS`
- `VERIFICATION: BLOCKED`
- `VERIFICATION: NEEDS_INPUT`

Then list concise evidence per failed or unresolved gate.
