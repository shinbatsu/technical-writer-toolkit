# Document types and information architecture

Policy version: `document-types@1.0.0`.

## Select by reader question

| Type | Reader question | Minimum structure |
| --- | --- | --- |
| Project Home / README | What is this and where do I go? | Purpose, scope, owner/team, navigation, architecture/environment/tool links |
| Tutorial | Teach me | Learning goal, prerequisites, guided scenario, result |
| How-to | How do I perform X? | Prerequisites, steps, expected result, validation, troubleshooting |
| Reference | How exactly is X defined? | Parameters, schema, statuses, limits, exact behavior |
| Explanation | Why or how does X work? | Context, model, constraints, rationale, examples, useful diagrams |
| RFC | Should we adopt X? | Problem, proposal, alternatives, trade-offs, risks, open questions, stakeholders |
| ADR | Why did we choose X? | Status, context, decision, alternatives, rationale, consequences, follow-ups |
| Decision Log | What decisions were made? | Date, decision, short rationale, RFC/ADR link |
| Runbook | What must an operator do? | Trigger, diagnosis, actions, validation, rollback, escalation |
| Troubleshooting | Why does X fail? | Symptom, probable causes, diagnosis, resolution |
| Knowledge Base article | What reusable fact must readers know? | One atomic knowledge unit and canonical links |
| Glossary | What does X mean? | Canonical term, definition, aliases, deprecated terms |
| Process | How does work flow across roles? | Trigger, actors, states, steps, gates, outputs, exceptions |
| Checklist | What must be confirmed? | Scope, ordered checks, pass condition, owner/escalation |

Do not mix incompatible types without clear sections. Prefer SPLIT when one
document tries to teach, serve as exact reference, and record a decision at
once.

## Information architecture

Derive structure from reader intent and existing conventions. Do not impose a
new hierarchy before inspecting the selected destination. When no structure
exists, this neutral starting point may be adapted:

```text
Documentation
├── Start Here
├── Tutorials
├── How-to Guides
├── Concepts and Explanations
├── Reference
├── Decisions (RFC, ADR, Decision Log)
├── Operations (Runbooks, Troubleshooting)
├── Products or Domains
└── Archive
```

## Placement rules

- Organize around reader tasks, not the reporting structure of the organization.
- Keep domain-specific context in its domain area; keep shared concepts,
  procedures, and references in reusable locations.
- A list of documents is not a knowledge registry. Use metadata reports, tags,
  or queries for inventories when the destination supports them.
- Recommend SPLIT, MERGE, MOVE, or archive actions when needed, but never
  execute move/archive automatically.
- Prefer an existing canonical document over a new sibling with overlapping
  scope.
- Link related documents only when the link supports a predictable reader
  journey.
