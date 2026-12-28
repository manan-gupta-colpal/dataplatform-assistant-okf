#!/usr/bin/env python3
"""Merge tools/image_desc_parts/batch_*.json into tools/image_descriptions.json."""
from __future__ import annotations
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
PARTS = ROOT / "tools" / "image_desc_parts"
OUT = ROOT / "tools" / "image_descriptions.json"
merged = {}
for p in sorted(PARTS.glob("batch_*.json")):
    data = json.loads(p.read_text(encoding="utf-8"))
    merged.update(data)
    print(f"merged {p.name}: {len(data)} keys")
OUT.write_text(json.dumps(merged, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"wrote {OUT} total={len(merged)}")
