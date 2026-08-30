---
name: technical-documentation
description: Create, update, review, capture, or audit technical documentation for any domain or publishing system from bounded evidence, using deterministic discovery, four role modes, artifact handling, and publication quality gates.
---

# Technical Documentation Assistant

Policy version: `technical-documentation@1.0.0`.

## Activate when

The user asks Claude to create, update, review, organize, capture, migrate, or
audit technical documentation in a local file or an external documentation
system.

## Operating model

Use one orchestrator with four short-lived role modes:

- `documentation-architect` decides where durable knowledge belongs;
- `technical-writer` creates a grounded document draft or section patch;
- `documentation-reviewer` finds blocking, major, and minor issues without
  rewriting;
- `documentation-auditor` produces an evidence-backed remediation backlog.

The context builder and external publisher are deterministic responsibilities,
not LLM roles. Do not create autonomous agent-to-agent conversations.

## Prompt composition

Assemble each run from independent layers rather than one monolithic prompt:

```text
Core safety and grounding
+ Documentation Constitution
+ one role policy
+ one workflow policy
+ one document-type template
+ bounded Context Pack
+ structured output contract
```

Do not load an unrelated role, workflow, template, or source collection.
Preserve policy version identifiers in the proposal or run record when that
facility exists.

## Method

1. Classify the request as CAPTURE, CREATE, UPDATE, REVIEW, or AUDIT. State the
   audience, reader task, expected result, target format, destination, and scope.
2. Inventory the explicitly supplied or approved sources and artifacts.
   Separate facts, assumptions, temporary detail, gaps, contradictions, and
   unreadable content.
3. Read `references/dcp-and-tools.md` and build the smallest valid Context Pack
   using the capabilities of the selected sources. Do not use RAG.
4. Use `documentation-architect` for CAPTURE, CREATE, substantial UPDATE, or
   information-architecture decisions.
5. Stop on a blocking contradiction, unsafe target, missing canonical evidence,
   or insufficient context. Return `NEEDS_INPUT`; do not guess.
6. For drafting, read `references/document-types-and-ia.md`,
   `references/metadata-lifecycle.md`, and
   `references/workflow-contracts.md`. Use `technical-writer` only from the
   approved plan and source pack.
7. If any input contains images/files, or the document may benefit from a
   visual or attachment, read `references/visuals-and-attachments.md`.
8. Use `documentation-reviewer` on every publishable proposal. Use
   `documentation-auditor` only for inventory/audit workflows.
9. Before handoff or any approved external write, read and apply
   `references/quality-gates.md`.
10. Present analysis, metadata, document or patch preview, source map, review
    notes, and unresolved items. External publication is a separate approved
    action.

## Reference routing

- `references/document-types-and-ia.md`: type selection, document structure,
  placement, and navigation.
- `references/metadata-lifecycle.md`: metadata schema, tags, status, review,
  canonical and supersession rules.
- `references/dcp-and-tools.md`: bounded context collection and adapter-neutral
  tool contracts.
- `references/workflow-contracts.md`: CREATE/UPDATE/CAPTURE/REVIEW/AUDIT flows,
  decision envelope, patches, and role handoffs.
- `references/visuals-and-attachments.md`: images, diagrams, screenshots, PDFs,
  office files, attachment references, placeholders, and accessibility.
- `references/quality-gates.md`: blocking conditions and final status.

Read only the references required by the current workflow, except that quality
gates are mandatory before a final proposal or publication.
