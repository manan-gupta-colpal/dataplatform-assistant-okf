---
name: okf-office-to-bundle
description: >-
  Convert Office documents (.docx, .pptx, .xlsx) into an Open Knowledge Format
  (OKF) v0.3 Markdown bundle, extract media, and describe images in plain
  language. Use when the user asks to build or refresh an OKF bundle from
  Office files, convert docs/decks/spreadsheets to OKF, turn images into words
  for Markdown concepts, or regenerate this dataplatform-assistant-okf
  knowledge repo. Prefer this skill over ad-hoc conversion when working in
  this repository.
---

# Office documents → OKF bundle

Produces an OKF v0.3 concept tree from Office inputs. This repo intentionally
**does not** write `log.md`.

## Layout (agent-facing)

```
policies/             # Policy concepts
playbooks/            # Playbook concepts
references/           # Reference concepts
assets/               # extracted media (after logo cleanup)
index.md              # bundle root (okf_version: "0.3")
tools/                # converters + validator
```

Do **not** document, link, list, or mention any private archive folders for
original binaries in concept Markdown, `index.md`, `README.md`, or other
agent-facing text. The converter reads its input path from the `INPUT`
constant in `tools/convert_input_to_okf.py` only.

## Procedure

### 1. Place inputs

Add Office files to the converter `INPUT` directory defined in
`tools/convert_input_to_okf.py`. Do not put Markdown there. Do not name that
directory in generated content.

### 2. Convert

```bash
python tools/convert_input_to_okf.py
```

This extracts text/tables/slides, pulls OpenXML media into `assets/`, writes
concept Markdown with YAML frontmatter, directory `index.md` files, and root
`index.md`. It **never** creates `log.md`. Provenance uses `office://<filename>`
only (never a filesystem folder path).

### 3. Clean logos / duplicates

```bash
python .cursor/skills/okf-clean-logos/scripts/clean_logos.py --bundle .
```

### 4. Images → words

Preferred automated path (EasyOCR):

```bash
python tools/ocr_assets_to_words.py
python tools/inject_image_descriptions.py
```

That writes `tools/image_descriptions.json` (basename → text) and adds or
replaces an `# Image descriptions` section in each concept that lists assets.

For diagrams where OCR misses structure, use the Read tool (vision) on the
image and improve that entry in `tools/image_descriptions.json`, then re-run
`inject_image_descriptions.py`.

### 5. Validate (optional)

```bash
python tools/validate.py .
```

Treat `W120` on non-concept docs (e.g. README) as expected. Missing `log.md`
is allowed by OKF.

## Rules

1. **Do not invent facts.** Only extract what the Office source supports.
2. **Provenance:** keep `sources` pointing at `office://<filename>` (title = filename).
3. **Authorship:** set `generated.by` to your actor (e.g. `cursor/<model>`).
4. **No false verification.** Do not add `verified` for content you just generated.
5. **No log.md** in this repository unless the user explicitly asks for one.
6. **Never expose private input archives** in agent-facing Markdown or indexes.

## When refreshing

1. Add/replace Office files in the converter `INPUT` directory.
2. Re-run convert → clean logos → describe new/changed images → inject.
3. Diff concept Markdown before committing.
4. Grep the tree for the private folder name and remove any accidental mentions.

## References

- Spec notes: [tools/SPEC.md](../../../tools/SPEC.md)
- Frontmatter: [tools/frontmatter.md](../../../tools/frontmatter.md)
- Templates: [tools/templates.md](../../../tools/templates.md)
- Logo cleaner skill: [../okf-clean-logos/SKILL.md](../okf-clean-logos/SKILL.md)
