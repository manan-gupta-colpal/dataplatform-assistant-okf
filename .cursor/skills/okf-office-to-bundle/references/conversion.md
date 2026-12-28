# Conversion playbook (no committed scripts)

Private INPUT directory for originals (tracking only; never mention in output):
the folder named by convention next to the bundle root that holds `.docx` /
`.pptx` / `.xlsx` binaries. Agents must not link or list it.

## Slug

Lowercase the basename, strip extension, replace `&` with ` and `, replace
non-alphanumeric runs with `-`, trim `-`, max 80 chars. Concept file:
`<slug>-<sha1(filename)[:6]>.md`.

## Classify `(directory, type, tags)`

Filename heuristics (lowercase):

| If name contains | Directory | Type | Extra tags |
|------------------|-----------|------|------------|
| spicy mint, release deck, release template, workshop | references | Reference | spicy-mint, presentation |
| architecture, domain hierarchy, data dictionary, standards index, analyst usage, evaluator, sigma role | references | Reference | reference |
| standard, linting, handbook, technology selection, raw layer | policies | Policy | policy, standard |
| provisioning, setup, migration, prerequisite, access and roles, dockerfile, airflow | playbooks | Playbook | playbook |
| else `.xlsx` / `.pptx` | references | Reference | reference |
| else | references | Reference | document |

Also: `archived` / `old_don_t_use` → tag `archived`; `draft` → tag `draft`.

## Status

- `archived` or `old_don_t_use` in name → `status: deprecated`
- `draft` or `template` in name → `status: draft`
- else omit `status` (stable)

## Extract text

- **DOCX:** paragraphs; Heading styles → `#`/`##`/…; tables → Markdown tables.
- **PPTX:** per slide `## Slide N`; shape text; tables; notes as `_Notes:_ …`.
- **XLSX:** per sheet `## Sheet: Name`; first non-empty row as header; cap ~200
  rows per sheet with a truncation note.

## Extract media (optional)

From the OpenXML zip, copy `*/media/*` files (skip tiny &lt;32 bytes) to
`assets/<slug>__<media-filename>`.

## Concept frontmatter shape

```yaml
---
type: Policy | Playbook | Reference
title: "<human title from filename without extension>"
description: "Knowledge extracted from <filename>."
tags: [ ... ]
generated: { by: "<actor>", at: "<RFC3339 Z>" }
status: draft          # only if needed
sources:
  - id: src-<digest6>
    resource: "office://<filename>"
    title: "<filename>"
---
```

## Body sections (order)

1. One-line intro + footnote to `sources[].id`
2. `# Content` — extracted text (truncate huge bodies ~120k chars with a note)
3. `# Extracted assets` — bullet links if any media
4. `# External links found in the source` — if any hyperlinks in the package
5. `# Image descriptions` — after vision/OCR; one `## <basename>` per asset
6. Footnote definition `[^src-…]: <filename>`

## Root index frontmatter

```yaml
---
okf_version: "0.3"
title: "Data Platform Assistant Knowledge"
description: "OKF v0.3 bundle for CP data-platform standards, playbooks, and references, with image text descriptions embedded in concept Markdown."
---
```

Do not list private archive folders. Link `policies/`, `playbooks/`,
`references/`, and optionally note that `assets/` exists with descriptions
baked into concepts.
