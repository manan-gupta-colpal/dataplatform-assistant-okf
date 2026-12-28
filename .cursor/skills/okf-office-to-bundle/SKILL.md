---
name: okf-office-to-bundle
description: >-
  Convert Office documents (.docx, .pptx, .xlsx) into an Open Knowledge Format
  (OKF) v0.3 Markdown bundle and bake image meaning into concept Markdown. Use
  when building or refreshing this dataplatform-assistant-okf knowledge repo,
  converting decks/docs/spreadsheets to OKF, or adding image descriptions to
  concepts. This skill is Markdown-only (no committed scripts). Do not keep an
  assets/ image folder in the repo.
---

# Office documents → OKF bundle

Produce OKF v0.3 concepts from Office inputs. **Never write `log.md`.** Never
mention private Office-archive folder paths in agent-facing Markdown. Image
meaning belongs in each concept under `# Image descriptions`.

**Do not commit an `assets/` folder.** Extract images only long enough to
describe them, bake the text into Markdown, then delete the binaries.

There are **no Python files in this repo**. If you need automation, run
ephemeral commands in the shell and do not commit `.py` files.

## Agent-facing layout

```
policies/      # Policy concepts
playbooks/     # Playbook concepts
references/    # Reference concepts
index.md       # bundle root (okf_version: "0.3")
```

## Procedure

### 1. Inputs

Place Office files in the converter’s private `INPUT` directory (see
[references/conversion.md](references/conversion.md)). Do not name that
directory in generated content.

### 2. Convert each Office file → one concept

Follow [references/conversion.md](references/conversion.md):

1. Classify into `policies` / `playbooks` / `references` and set `type`, `tags`,
   optional `status` (`draft` / `deprecated`).
2. Extract text (headings, paragraphs, tables, slides, sheets).
3. Temporarily extract OpenXML media if needed, describe each image (vision
   Read tool and/or ephemeral OCR), then **delete the image files**.
4. Write Markdown with YAML frontmatter. Provenance:
   - `sources[].resource: "office://<original-filename>"`
   - `sources[].title: "<original-filename>"`
5. Body intro: extracted from `` `<original-filename>` `` — no folder paths.
6. Add `# Image descriptions` with one `## <descriptive-heading>` (or original
   media basename) per image — plain language only, no binary links.

### 3. Indexes

- Each of `policies/`, `playbooks/`, `references/`: `index.md` **without**
  frontmatter; bullets `* [Title](file.md) - description`.
- Root `index.md` **with** frontmatter: `okf_version: "0.3"`, `title`,
  `description`. Link the three directories only.
- **Do not** create `log.md` or `assets/`.

### 4. Validate by hand (or ephemeral checker)

Check [references/SPEC.md](references/SPEC.md) §11.1. Expected: README may warn
as non-concept (`W120`). Missing `log.md` is fine.

## Rules

1. Do not invent facts; only what the Office source supports.
2. `generated.by` = your actor (e.g. `cursor/<model>`); RFC 3339 `generated.at`.
3. No `verified` entries for content you just generated.
4. Never expose private input-archive paths in Markdown, indexes, or README.
5. Do not commit `.py`, `__pycache__`, OCR temps, or image `assets/`.
6. Bake image text into MD; consumers must not need binary images.

## When refreshing

1. Add/replace Office files in the private INPUT directory.
2. Convert → describe images → bake into MD → delete temp media → refresh indexes.
3. Diff before committing; grep for accidental private-folder or `assets/` mentions.

## References

- [references/conversion.md](references/conversion.md)
- [references/SPEC.md](references/SPEC.md)
- [references/frontmatter.md](references/frontmatter.md)
- [references/templates.md](references/templates.md)
