#!/usr/bin/env python3
"""Inject image description JSON into OKF concept Markdown files.

Reads tools/image_descriptions.json shaped as:
  { "assets/foo.png": "Plain-language description...", ... }

For each concept that lists Extracted assets, writes/replaces an
`# Image descriptions` section with those texts.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
DESC_PATH = ROOT / "tools" / "image_descriptions.json"
SECTION_RE = re.compile(
    r"\n# Image descriptions\n.*?(?=\n# |\n\[\^|\Z)",
    re.DOTALL,
)
ASSET_LINK_RE = re.compile(r"\[([^\]]+)\]\((?:\.\./)?assets/([^)]+)\)")


def load_descriptions() -> dict[str, str]:
    if not DESC_PATH.exists():
        raise SystemExit(f"missing {DESC_PATH}")
    raw = json.loads(DESC_PATH.read_text(encoding="utf-8"))
    out: dict[str, str] = {}
    for k, v in raw.items():
        key = k.replace("\\", "/")
        if key.startswith("assets/"):
            key = key[len("assets/") :]
        out[unquote(key)] = str(v).strip()
    return out


def concept_files() -> list[Path]:
    files: list[Path] = []
    for d in ("policies", "playbooks", "references"):
        base = ROOT / d
        if not base.exists():
            continue
        for p in base.rglob("*.md"):
            if p.name == "index.md":
                continue
            files.append(p)
    return files


def build_section(asset_names: list[str], descs: dict[str, str]) -> str:
    lines = [
        "",
        "# Image descriptions",
        "",
        "Plain-language text transcribed or described from extracted media "
        "so agents can use the visuals without opening the binary files.",
        "",
    ]
    any_desc = False
    for name in asset_names:
        text = descs.get(name) or descs.get(unquote(name))
        if not text:
            continue
        any_desc = True
        lines.append(f"## {name}")
        lines.append("")
        lines.append(text)
        lines.append("")
    if not any_desc:
        return ""
    return "\n".join(lines)


def inject_file(path: Path, descs: dict[str, str]) -> bool:
    text = path.read_text(encoding="utf-8")
    if "# Extracted assets" not in text:
        return False
    names = [unquote(m.group(2)) for m in ASSET_LINK_RE.finditer(text)]
    if not names:
        return False
    section = build_section(names, descs)
    if not section:
        return False
    # Drop previous image-descriptions section if present
    text = SECTION_RE.sub("\n", text)
    # Insert before first footnote definition or at end
    m = re.search(r"\n\[\^[^\]]+\]:", text)
    if m:
        text = text[: m.start()] + section + text[m.start() :]
    else:
        text = text.rstrip() + "\n" + section + "\n"
    path.write_text(text, encoding="utf-8")
    return True


def main() -> None:
    descs = load_descriptions()
    changed = 0
    for path in concept_files():
        if inject_file(path, descs):
            changed += 1
            print(f"OK  {path.relative_to(ROOT)}")
    print(f"\nUpdated {changed} concept files with {len(descs)} descriptions")


if __name__ == "__main__":
    main()
