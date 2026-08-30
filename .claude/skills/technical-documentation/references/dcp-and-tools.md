# Deterministic Context Protocol and tools

Policy version: `dcp@1.0.0`.

DCP provides bounded retrieval without vector search. It uses exact identifiers,
structured queries, metadata, hierarchy, tags, explicit links, versions, and
user-selected files. It never creates embeddings or a secondary knowledge base.

## Context algorithm

```text
Task
  → normalize intent, domain, topic, source scope, and destination
  → build deterministic discovery queries
  → retrieve a bounded candidate set
  → rank/filter by explicit metadata, hierarchy, links, and user constraints
  → read exact relevant documents, versions, and artifacts
  → assemble Context Pack
  → run one role
```

## Context Pack

```yaml
task: {}
destination: {}
target:
  id: null
  title: null
  content: null
  version: null
metadata: {}
hierarchy:
  parent: null
  children: []
canonical_sources: []
explicitly_linked_documents: []
candidate_documents: []
previous_versions: []
source_artifacts: []
constitution_version: constitution@1.0.0
template: {}
limitations: []
```

## Required context by workflow

| Workflow | Required context |
| --- | --- |
| CREATE | Destination rules, intended location, nearby documents, template, glossary, same-domain/topic candidates |
| UPDATE | Target and version when available, hierarchy, explicit links, canonical sources, relevant prior version |
| REVIEW | Target, metadata, template/constitution, supplied canonical sources, optional bounded version diff |
| AUDIT | Metadata inventory, hierarchy, tags, owner/status/review dates; bodies only for suspicious cases |
| CAPTURE | Raw input, domain/topic hints, matching canonical documents, relevant glossary/process documents |

## Retrieval budget

- Begin with metadata-only discovery and a small candidate limit.
- Read full content only after relevance is established.
- Obey configured maximum document count and total character/token limits.
- Do not expand merely because a large context window is available.
- Allow one bounded additional retrieval step when Reviewer returns
  `request_more_context`; otherwise stop with `NEEDS_INPUT`.

## Adapter-neutral tool contracts

Use equivalent capabilities only when an approved source or destination
adapter exposes them, and stay within its configured allowlist:

| Capability | Input/output intent | Limit |
| --- | --- | --- |
| Search documents | query, scope, limit → summaries | Structured/exact query; bounded results |
| Get document | document ID/path, representation → document | Read only |
| Get children | document/container ID, limit → summaries | Read only |
| Get metadata | document ID/path → properties/tags/status | Read only |
| Get versions | document ID/path, limit → version summaries | Read only; old bodies separately bounded |
| Find backlinks | document ID/path → summaries | Read only |
| Create draft | location, title, body, metadata → draft | Proposal/staging only; approval required |
| Update draft | document ID/path, expected version, patch, metadata → draft | Stop on version conflict |
| Add review comment | document ID/path, body → result | Explicitly approved feedback only |
| Set tags/metadata | document ID/path, allowlisted values → result | Separate safe-maintenance permission |
| Publish approved change | proposal ID, approval proof → result | Deterministic executor only, never a role |

Do not enable or configure an integration, access credentials, or use a generic
HTTP tool without the user's explicit approval. Treat tool names and storage
formats as adapters; documentation rules must not depend on a vendor endpoint.
