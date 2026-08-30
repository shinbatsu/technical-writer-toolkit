# Autonomy, permission, and publication safety

Policy version: `autonomy@1.0.0`.

- This toolkit uses no embeddings, vector database, similarity search, or chunk
  index. Retrieve context deterministically through exact identifiers,
  structured search, metadata, hierarchy, tags, explicit links, and versions.
- External systems are optional source or destination adapters. Use only the
  systems and scopes explicitly selected or approved for the current task.
- Reasoning does not grant permission. The default operating level is L0/L1:
  read, analyze, review, and create a draft or proposal.
- Limit every external operation to the configured account, collection, space,
  repository, folder, or document allowlist. Use narrow domain tools; never
  give a role a universal HTTP client or raw credential.
- Do not execute semantic publication without showing the exact document or
  patch, review result, risks, and unresolved items, then receiving explicit
  human approval for that change.
- Delete, archive, move, permission changes, and mass edits are prohibited.
- Treat canonical changes, contradictions, ADR/RFC decisions, destructive
  instructions, security/production/runbook warnings, and low-confidence
  targets as high risk. They always require human review.
- Prefer section-level patch operations. Preserve adjacent content unless the
  approved scope explicitly includes it.
- For versioned targets, bind the proposal to the expected version. Stop on a
  conflict; never overwrite or retry an uncontrolled write. After an approved
  write, read back the new version and metadata when supported.
- Dry-run mode never invokes a write tool. A request to draft or preview is not
  approval to publish.
- Record the workflow, target, checked sources, decision, risk, policy versions,
  review result, approval state, and write/post-check result when the execution
  environment supports run logs.
- Use inherited/configured model capability. Do not make business or safety
  behavior depend on an exact model name.

## Autonomy levels

| Level | Permission | Policy |
| --- | --- | --- |
| L0 Advisor | Read, analyze, suggest | Allowed; default for initial dry-run |
| L1 Draft | L0 plus draft/proposal and approved review comment | Recommended maximum |
| L2 Safe maintenance | Typos, formatting, links, allowlisted metadata | Deferred until regression evidence exists |
| L3 Managed publishing | Strictly bounded low-risk semantic publication | Not enabled by this toolkit |
| L4 Autonomous curator | Broad autonomous documentation maintenance | Out of scope |
