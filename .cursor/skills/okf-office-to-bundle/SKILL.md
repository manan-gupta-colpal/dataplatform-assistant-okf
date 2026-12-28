---
name: okf-office-to-bundle
description: >-
  Convert Office documents (.docx, .pptx, .xlsx) into an Open Knowledge Format
  (OKF) v0.3 Markdown bundle and bake image meaning into concept Markdown. Use
  when building or refreshing this dataplatform-assistant-okf knowledge repo,
  converting decks/docs/spreadsheets to OKF, or adding image descriptions to
  concepts. This skill is Markdown-only (no committed scripts).
---

# Office documents → OKF bundle

Produce OKF v0.3 concepts from Office inputs. **Never write `log.md`.** Never
mention private Office-archive folder paths in agent-facing Markdown. Image
meaning belongs in each concept under `# Image descriptions`.

There are **no Python files in this repo**. If you need automation, run
ephemeral commands in the shell and do not commit `.py` files.

## Agent-facing layout

```
policies/      # Policy concepts
playbooks/     # Playbook concepts
references/    # Reference concepts
assets/        # extracted media (optional; text is in the MD)
index.md       # bundle root (okf_version: "0.3")
```

## Procedure

### 1. Inputs

Place Office files in the converter’s private `INPUT` directory (see the
`INPUT` path convention in [references/conversion.md](references/conversion.md)).
Do not name that directory in generated content.

### 2. Convert each Office file → one concept

Follow [references/conversion.md](references/conversion.md):

1. Classify into `policies` / `playbooks` / `references` and set `type`, `tags`,
   optional `status` (`draft` / `deprecated`).
2. Extract text (headings, paragraphs, tables, slides, sheets).
3. Optionally extract OpenXML `*/media/*` into `assets/<slug>__<media-name>`.
4. Write Markdown with YAML frontmatter. Provenance:
   - `sources[].resource: "office://<original-filename>"`
   - `sources[].title: "<original-filename>"`
5. Body intro: extracted from `` `<original-filename>` `` — no folder paths.
6. If media exists, list under `# Extracted assets` with relative links
   `../assets/...`.
7. After describing images (vision Read tool and/or ephemeral OCR), add
   `# Image descriptions` with one `## <asset-basename>` per image.

### 3. Indexes

- Each of `policies/`, `playbooks/`, `references/`: `index.md` **without**
  frontmatter; bullets `* [Title](file.md) - description`.
- Root `index.md` **with** frontmatter: `okf_version: "0.3"`, `title`,
  `description`. Link the three directories and optionally `assets/`.
- **Do not** create `log.md`.

### 4. Validate by hand (or ephemeral checker)

Check [references/SPEC.md](references/SPEC.md) §11.1 mentally or with a
throwaway command. Expected: README may warn as non-concept (`W120`). Missing
`log.md` is fine.

## Rules

1. Do not invent facts; only what the Office source supports.
2. `generated.by` = your actor (e.g. `cursor/<model>`); RFC 3339 `generated.at`.
3. No `verified` entries for content you just generated.
4. Never expose private input-archive paths in Markdown, indexes, or README.
5. Do not commit `.py`, `__pycache__`, or OCR temp artifacts.
6. Prefer baking image text into MD over asking consumers to open binaries.

## When refreshing

1. Add/replace Office files in the private INPUT directory.
2. Convert → describe images → bake into MD → refresh indexes.
3. Diff before committing; grep for accidental private-folder mentions.

## References

- [references/conversion.md](references/conversion.md) — classify, extract, frontmatter shape
- [references/SPEC.md](references/SPEC.md)
- [references/frontmatter.md](references/frontmatter.md)
- [references/templates.md](references/templates.md)
