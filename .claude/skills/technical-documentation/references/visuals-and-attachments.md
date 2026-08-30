# Visuals and attachments

Policy version: `artifacts@1.0.0`.

Visuals and files are evidence or deliverables, not decoration. A document must
remain understandable when an optional visual is unavailable.

## Artifact intake

For every supplied image or file, record:

```yaml
artifact_id: stable-slug
filename: exact-name.ext
kind: image | screenshot | diagram | pdf | document | spreadsheet | presentation | archive | other
purpose: source-evidence | publishable-attachment | visual-reference | unknown
accessible: true | false | partial
inspected_scope: page/slide/sheet/cell/figure/timestamp or null
source_owner: known value or null
limitations: []
sensitive_content: none | possible | confirmed
```

- Inspect only the parts relevant to the reader task.
- Preserve PDF page numbers, slide numbers, sheet/cell ranges, figure labels,
  and timestamps in the source map.
- Do not infer text or facts from unreadable scans, cropped screenshots, hidden
  spreadsheet cells, unsupported formats, or password-protected files.
- Request a readable export or mark `accessible: false` when content cannot be
  verified.
- Never upload an artifact to an unapproved service.
- Check screenshots and exports for credentials, tokens, personal data,
  account IDs, internal URLs, and environment secrets before proposing reuse.

## Decide whether a visual is needed

Add a visual only when it materially clarifies relationships that prose or a
small table cannot express as well:

| Information | Preferred visual |
| --- | --- |
| System structure | C4 diagram |
| Process with roles/gates | BPMN or compact flow |
| Component interaction over time | Sequence diagram |
| Lifecycle or status transitions | State diagram |
| Data entities and relationships | ERD |
| Dependencies or canonical links | Graph |
| UI operation that depends on location | Annotated screenshot |

Do not add decorative hero images, generic stock art, or a diagram that merely
repeats an adjacent list. Do not assume that Mermaid, PlantUML, draw.io, or
another format is supported by the target publishing system; state the
recommended format and confirm rendering support separately.

## Missing visual marker

When a useful visual cannot yet be produced from verified data, insert this
visible marker in the proposal at the intended position:

```text
[VISUAL-TODO id="visual-<stable-slug>" required="yes|no"]
Purpose: <reader question the visual answers>
Type: <C4|BPMN|sequence|state|ERD|graph|annotated-screenshot|other>
Placement: <before/after named section>
Source data: <exact documents/files/sections, or NEEDS_SOURCE>
Content: <entities, steps, states, or callouts that must appear>
Caption: <proposed caption>
Alt text: <meaningful description of the key relationship or insight>
Acceptance: <how a reviewer knows the visual is correct>
Status: NEEDS_SOURCE | NEEDS_DESIGN | READY_TO_RENDER
[/VISUAL-TODO]
```

`required="yes"` means the document cannot pass publication gates until the
visual is supplied and reviewed. Use `required="no"` when prose is sufficient
and the visual is an enhancement.

## Missing attachment marker

```text
[ATTACHMENT-TODO id="attachment-<stable-slug>" required="yes|no"]
Purpose: <why the reader needs the file>
Expected file: <stable filename and format>
Placement: <named section>
Source/owner: <system or person, or NEEDS_OWNER>
Version/date: <required version or UNKNOWN>
Validation: <checks before attachment>
Link text: <reader-oriented link label>
Status: NEEDS_SOURCE | NEEDS_REVIEW | READY_TO_ATTACH
[/ATTACHMENT-TODO]
```

Prefer linking a maintained canonical file over copying its contents into the
document. Never use a filename such as “latest” without owner/version context.

## Accessibility and review

- Alt text states the purpose and important relationship, not only appearance.
- Captions identify scope, version/date when relevant, and source.
- Do not encode meaning through color alone.
- Keep labels readable at the expected rendered width.
- A reviewer verifies factual correspondence, redaction, placement, caption,
  alt text, source, and lifecycle owner.
- Remove resolved TODO markers from final content. Do not publish unresolved
  required markers unless the approver explicitly accepts that limitation.
