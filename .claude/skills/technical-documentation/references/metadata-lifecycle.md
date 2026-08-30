# Metadata and lifecycle

Policy version: `metadata@1.0.0`.

## Metadata contract

```yaml
doc_type: home | tutorial | how-to | explanation | reference | process | checklist | runbook | troubleshooting | adr | rfc | decision-log | kb | glossary
domain: string | null
audience: []
owner: string | null
status: draft | subject-review | editorial-review | current | deprecated | archived | superseded
last_reviewed: date | null
next_review: date | null
canonical: boolean
applies_to: []
source_of_truth: string | null
related_work_items: []
related_repositories: []
related_rfc: []
related_adr: []
tags: []
```

Never invent a metadata value. A draft may have `owner: null`; an ownerless
document cannot pass as healthy/current.

## Tags and properties

Use predictable prefixed tags when the destination supports them:

```text
doc-type:<value>
domain:<value>
audience:<value>
lifecycle:<value>
```

Keep complex values such as owner, review dates, and source of truth in
allowlisted native properties or a standardized metadata block. Adapt storage
to the destination without changing the semantic contract.

## Lifecycle

```text
Draft → Subject Review → Editorial Review → Current
                                      ├→ Deprecated → Archived
                                      └→ Superseded (ADR/RFC)
```

- `last modified` is not evidence of factual freshness.
- `last reviewed`, `next review`, owner, and status determine health.
- Subject-matter review and editorial review are distinct gates.
- Preserve decision history. Mark replaced ADRs/RFCs Superseded and link the
  replacement; do not rewrite the old decision.
- A canonical document must not become Current while ownership,
  contradictions, or required review remains unresolved.
