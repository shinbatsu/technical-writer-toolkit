# Technical Documentation Assistant — Codex adapter

This repository's documentation method is shared across coding agents. The
canonical policy and workflow materials remain in this repository; the
`.claude/` directory name is an implementation detail, not a limitation on who
may use them.

## Activate for documentation work

When the user asks to create, update, capture, review, organize, migrate, or
audit technical documentation:

1. Read `DOCUMENTATION_ASSISTANT.md` and then `CLAUDE.md`.
2. Read `.claude/skills/technical-documentation/SKILL.md`.
3. Load only the references required by the selected workflow. Always load
   `references/quality-gates.md` before a final proposal or publication.
4. Treat CAPTURE, CREATE, UPDATE, REVIEW, and AUDIT as workflow names, not as
   Claude-specific slash commands. Natural-language requests select the same
   workflow in Codex.

## Required behavior

- Apply the Documentation Constitution in
  `.claude/rules/documentation-constitution.md` to every draft, patch, and
  review.
- Use the Architect, Writer, Reviewer, and Auditor documents under
  `.claude/agents/` as role policies. They are bounded reasoning modes, not a
  requirement to create autonomous subagents.
- Work from explicitly selected sources or an approved connector only. Do not
  use RAG, embeddings, vector search, or a secondary knowledge base.
- Do not invent facts, metadata, owners, versions, or source locations. Label
  gaps as `TODO(source needed)` or `Requires confirmation`.
- Default to analysis, draft, review, and preview. Do not write to Confluence
  or another external destination without explicit approval for the exact
  proposed change.
- Return the handoff and `VERIFICATION` status required by `CLAUDE.md`.

## Platform mapping

- Claude Code may use the convenience commands in `.claude/commands/`.
- Codex follows the corresponding workflow from a natural-language request;
  it does not depend on Claude Code slash-command support.
- Configure any source or destination connector separately for the active
  agent and keep its account, space, and page scope allowlisted.
