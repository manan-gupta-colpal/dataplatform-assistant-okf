---
name: okf-clean-logos
description: >-
  Removes brand logos, tool icons, blank pads, and exact-duplicate images from an
  OKF bundle assets folder while keeping architecture diagrams, UI screenshots,
  and process diagrams. Use when cleaning OKF output assets, removing Colgate /
  KPMG / GitHub / Atlan / Terraform / Python / Docker / Airflow / BigQuery logos,
  deduplicating Spicy Mint deck images, or preparing NotebookLM uploads.
---

# OKF clean logos

Run this after Office→OKF conversion when `output/assets/` still has branding
chrome (logos, square tool icons, blank black pads) mixed with real diagrams.

## Goal

- **Remove:** brand wordmarks/logos (Colgate, KPMG, Atlan, GitHub, Data Platforms
  team cards, Domo marketing art), square tool icons (Terraform, Python, Docker,
  Airflow pinwheel, BigQuery, Atlan mark), blank/near-blank pads, exact byte
  duplicates.
- **Keep:** architecture diagrams, SOP/process diagrams, console/UI screenshots
  with readable content, schema screenshots, Dockerfile/code screenshots.

## Procedure

1. Ensure the OKF bundle root exists (default `output/` with `assets/`).
2. Run the project cleaner:

```bash
python .cursor/skills/okf-clean-logos/scripts/clean_logos.py --bundle output
```

3. Review the printed `removed` / `kept` summary.
4. Spot-check survivors: open any remaining small/square/dark-background images
   with the Read tool. If it is only a logo/icon, delete it and re-run:

```bash
python .cursor/skills/okf-clean-logos/scripts/clean_logos.py --bundle output --purge-named path1.png path2.png
```

5. Rewrite is automatic: markdown `../assets/...` links are dropped or retargeted;
   root `index.md` asset blurb is updated.
6. If flat Notebook packs exist, rebuild them:

```bash
python tools/flatten_for_notebook.py
```

7. Validate:

```bash
python tools/validate.py output
```

## Detection rules (script)

The script classifies an image as a logo/icon when any of these hold:

- Exact duplicate of another kept file (SHA-256) → keep one canonical copy.
- Tiny file (`<= 3KB`) or strip/banner height `<= 50`.
- Pixel area `<= 100000`.
- Square tile (`aspect <= 1.15`, `max side <= 700`) with dark edge background.
- Large square canvas (`>= 1024`) that is mostly solid black/white (`>= 88%`
  near-solid pixels) — typical padded logo/icon from PowerPoint.
- Near-blank (`<= 8` unique colors on a 48px thumb).
- Optional `--purge-named` for vision-confirmed leftovers.

Prefer keeping files whose names contain `architecture` only when they fail the
logo tests above (architecture packs still embed KPMG/icon pads).

## Do not

- Do not delete screenshots that show UI text, schemas, terminals, or multi-box
  diagrams just because a small logo appears inside them.
- Do not invent OCR brand matching unless Tesseract is installed; use heuristics
  + visual spot-check instead.
