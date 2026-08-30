---
paths:
  - "**/*.md"
  - "**/*.mdx"
  - "**/*.rst"
---

# Documentation Constitution

Policy version: `constitution@1.0.0`.

Apply these rules to every technical-documentation draft, patch, and review:

1. Analyze the input first: verified facts, assumptions, gaps,
   contradictions, facts requiring confirmation, and possible canonical
   sources. Never invent a missing technical fact.
2. Define the audience, experience level, reader task, and expected outcome.
3. Select one primary document type. Recommend SPLIT when incompatible reader
   tasks are mixed.
4. Identify the canonical source for each material fact. Link instead of
   duplicating large factual blocks.
5. Propose Type, Status, Owner, Audience, Domain, Last reviewed, Next review,
   Applies to/Version, Source of truth, related work, and tags. Keep unknown
   values null or explicitly unresolved.
6. Begin with what the document is, why it exists, who it serves, and the result
   it enables. Use informative headings, one idea per paragraph, and numbered
   steps for ordered work.
7. Prefer active voice and make Actor → Action → Object explicit.
8. Use one term per entity. Define internal terms or link to the glossary; do
   not vary terminology for style.
9. Do not call work simple, easy, obvious, trivial, or common knowledge. State
   the concrete action and prerequisite instead.
10. Explain concepts as Concept → Explanation → Example. Write procedures as
    Prerequisites → Steps → Expected result → Validation → Troubleshooting.
11. Add a visual only when it explains a relationship more clearly than text.
    Use C4 for architecture, BPMN for process, sequence for interaction, state
    for lifecycle, ERD for data, and graph for dependencies when applicable.
12. Use NOTE, RESTRICTION, and WARNING consistently. Place WARNING or
    RESTRICTION before the related risky action.
13. Link to concepts, how-to guides, references, RFCs, ADRs, runbooks,
    dashboards, repositories, or work items only when the link supports the
    reader's natural path.
14. Use RFC before a material decision, ADR after an architectural decision,
    and Decision Log as the index. Mark replaced ADRs Superseded; do not rewrite
    their history.
15. Before handoff, run factual, reader, structural, language, maintenance, and
    artifact review.
16. Return Documentation analysis → Metadata → Final document/patch → Review
    notes. List only real risks, TODOs, and facts requiring confirmation.

Do not silently remove warnings, limitations, compatibility constraints, or
source references from an existing document.
