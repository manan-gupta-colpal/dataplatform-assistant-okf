# dataplatform-assistant-okf

OKF v0.3 knowledge bundle for Colgate data-platform standards, playbooks, and references.

Original Office files live in [`source-documents/`](source-documents/). Concept Markdown (with YAML frontmatter) is under `policies/`, `playbooks/`, and `references/`. Extracted diagrams and screenshots are in `assets/`, with plain-language `# Image descriptions` sections inside the related Markdown files.

This bundle intentionally has **no `log.md`**.

## Quick start for agents

Use the project skill [`.cursor/skills/okf-office-to-bundle/SKILL.md`](.cursor/skills/okf-office-to-bundle/SKILL.md) to refresh the bundle from Office inputs.

```bash
python tools/convert_input_to_okf.py
python .cursor/skills/okf-clean-logos/scripts/clean_logos.py --bundle .
# describe images → tools/image_descriptions.json
python tools/inject_image_descriptions.py
```

## Bundle entry

Start at [`index.md`](index.md).
