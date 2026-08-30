# Workflow and output contracts

Policy version: `workflows@1.0.0`.

## Architect decision envelope

```yaml
action: CREATE | UPDATE | SPLIT | MERGE | NO_DOCUMENTATION
document_type: string | null
confidence: 0.0
target_document_id: string | null
canonical_sources: []
checked_candidates: []
missing_information: []
contradictions: []
risk: low | medium | high
requires_human_review: true
proposed_structure: []
reasoning_summary: string
```

All control fields are structured. Free text belongs only in draft,
review-notes, and concise reasoning-summary fields.

## Patch contract

Existing documents use a patch plan by default:

```yaml
operations:
  - operation: ADD_SECTION | REPLACE_SECTION | REMOVE_SECTION | UPDATE_METADATA | NO_CHANGE
    anchor_or_section: string | null
    content: string | null
    reason: string
```

Every operation must map to the approved request and source pack. Removing a
section requires an explicit reason and human review. Full-document
regeneration is exceptional and must explain why a bounded patch is unsafe or
impossible.

## UPDATE

```text
Request → normalize intent → target/candidate context → Architect confirms
target → fact/contradiction gate → Writer patch → Reviewer → quality gates →
diff/proposal → explicit approval → deterministic update → version/metadata
post-check when supported
```

## CREATE

1. Discover existing knowledge and potential duplicates.
2. Architect justifies CREATE instead of UPDATE.
3. Select document type, location, canonical status, and metadata.
4. Writer drafts only from the approved plan and source pack.
5. Reviewer checks duplication, grounding, template, and artifacts.
6. Present preview and gates; approval precedes external creation.

## CAPTURE → CURATE

1. Extract verified facts, assumptions, temporal details, gaps, and
   contradictions from the input.
2. Find canonical documents.
3. Architect returns UPDATE, CREATE, SPLIT, MERGE, or NO_DOCUMENTATION.
4. Produce a proposal only for durable knowledge.

`NO_DOCUMENTATION` is a valid result for a one-time detail with no evergreen
reader value.

## REVIEW

Review factual grounding, reader goal, structure/type, language/terminology,
maintenance/metadata, and visual/attachment handling. Do not rewrite during
review. Every issue has severity, location, problem, evidence, and action.

## AUDIT

Input is a bounded metadata inventory, hierarchy, tags, and link state. Return
a prioritized backlog for missing owner/type/status/review dates, stale or
orphan documents, duplicate canonicals, inconsistent taxonomy, mixed-purpose
documents, deprecated references, broken navigation, unresolved artifact
markers, and knowledge gaps. Do not mass edit.

## Risk gate

Risk is high when any condition is true:

- a canonical document receives a semantic change;
- a contradiction exists;
- an ADR/RFC or architectural decision is involved;
- an instruction is destructive or deprecating;
- a security, production, or runbook warning is affected;
- target confidence is below the configured threshold.

High risk always requires human review. Model escalation, if available, does
not replace approval or evidence.
