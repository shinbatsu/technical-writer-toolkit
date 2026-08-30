# Quality gates

Policy version: `quality-gates@1.0.0`.

Run every applicable gate before handing off a proposal. A blocking failure
stops publication; do not average failures into a score.

| Gate | PASS condition | Blocking examples |
| --- | --- | --- |
| QG-01 Intent | Audience, level, reader task, expected result, workflow, format, destination, and scope are explicit | Unknown reader task or ambiguous destination |
| QG-02 Grounding | Material claims map to exact accessible sources; assumptions and gaps are labeled | Unsupported claim, fabricated value, unreadable source treated as verified |
| QG-03 Discovery | CREATE records bounded checked candidates and explains why UPDATE is wrong | No pre-create search, likely duplicate, competing canonical documents |
| QG-04 Target and risk | Architect output is structurally complete; target and risk are justified | Wrong/low-confidence target, contradiction, unsafe scope |
| QG-05 Document quality | Type and template fit; opening explains purpose/audience/result; terminology and warnings follow the Constitution | Mixed incompatible types, missing prerequisite, warning after dangerous step |
| QG-06 Metadata | Type, owner, status, audience, domain, review state, canonical/source-of-truth fields are present or explicitly unresolved | Canonical/current document without owner or unresolved source |
| QG-07 Patch scope | Existing-document change uses bounded operations and preserves unrelated sections | Silent retargeting, full regeneration without justification, adjacent content drift |
| QG-08 Visuals/files | Every used artifact was inspected within stated limits; visuals are necessary, sourced, accessible, and safe; TODO markers have complete contracts | Claimed review of inaccessible file, leaked secret, required unresolved visual, missing alt text/source |
| QG-09 Independent review | Reviewer checked factual, reader, structural, language, maintenance, and artifact dimensions; every issue has required fields | Blocking issue unresolved or review omitted |
| QG-10 Permission | Exact preview/diff and unresolved items were shown; semantic external write has explicit approval | Draft request treated as publish approval; delete/move/archive/permission change |
| QG-11 Concurrency | Versioned update binds to expected version and approved write has a post-check when supported | Version conflict, blind overwrite, uncontrolled retry |
| QG-12 Traceability | Handoff lists sources, checked candidates, decision, risk, policy versions, review result, approval/write state, and limitations | Missing source map or misleading completion claim |

## Overall status

- `VERIFICATION: PASS` — every applicable gate passes; no blocking issue or
  required unresolved artifact remains.
- `VERIFICATION: BLOCKED` — a safety, grounding, contradiction, target,
  permission, required-artifact, or concurrency condition failed.
- `VERIFICATION: NEEDS_INPUT` — verification cannot complete because a source,
  owner decision, target, readable artifact, connector, or approval is absent.

## Prompt-toolkit acceptance checklist

- No workflow uses embeddings, vector search, or a secondary knowledge base.
- Retrieval is deterministic, bounded, and restricted to approved sources.
- Architect decisions, patch operations, review issues, and audit findings use
  their structured contracts.
- Writer does not run after a blocking contradiction and does not invent
  missing owner or technical values.
- Existing documents use patch operations by default.
- Meaningful external publication requires human approval; dry-run never writes.
- Versioned publication checks the expected version and stops on conflict.
- Credentials never enter model context or logs.
- Connector errors and rate limits never trigger an uncontrolled repeated write.
- README explains the first safe workflow.

If this prompt toolkit later becomes an application, add automated schema
validation, contract tests, and a regression corpus of at least 30 fixed cases.
The corpus must cover duplicate→UPDATE, conflicting values→BLOCK, temporary
detail→NO_DOCUMENTATION, concept+procedure→SPLIT, unknown owner→null,
single-section patch isolation, version conflict, and competing canonicals.
