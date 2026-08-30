# Technical Documentation Assistant

This is the agent-neutral entry point for this repository's technical
documentation method. It may be used by Claude Code, Codex, or another agent
that can read repository instructions and access explicitly approved sources.

## Purpose

Turn a natural-language documentation request into a grounded, correctly
placed, independently reviewed document or patch proposal. The method is not
an API client, RAG system, or autonomous publisher.

## Shared workflow

1. Classify the request as CAPTURE, CREATE, UPDATE, REVIEW, or AUDIT.
2. State the audience, reader task, expected result, target format,
   destination, and scope.
3. Inventory only supplied or explicitly approved sources and artifacts.
4. Build the smallest deterministic Context Pack needed for the task.
5. Use the appropriate role policy: Architect, Writer, Reviewer, or Auditor.
6. Before handoff, apply every applicable quality gate.
7. Show the exact proposal or section-level patch, source map, risks, review
   results, unresolved items, and `VERIFICATION` status.
8. Treat external publication as a separate action requiring explicit approval.

## Canonical policy locations

The files below deliberately use the existing `.claude/` path so Claude Code
can discover its native integrations. Their content is platform-neutral and is
also normative for other agents.

| Purpose | Canonical location |
| --- | --- |
| Core contract and handoff | `CLAUDE.md` |
| Documentation constitution | `.claude/rules/documentation-constitution.md` |
| Source integrity and publication safety | `.claude/rules/` |
| Workflow method and reference routing | `.claude/skills/technical-documentation/SKILL.md` |
| Role policies | `.claude/agents/` |
| Claude Code convenience commands | `.claude/commands/` |
| Connector example | `mcp-configs/` |

## Cross-agent compatibility

Role names and workflow names express responsibilities, not platform features.
An agent without slash commands or native subagents must still perform the
equivalent workflow in sequence. Agents must not infer access to Confluence or
another external system from this repository: each connector, account, and
allowed scope is configured and approved independently.

The root `AGENTS.md` is the Codex adapter. `CLAUDE.md` and `.claude/` provide
the Claude Code adapter. Keep shared policy in the canonical files above; do
not fork the substantive rules by agent.
