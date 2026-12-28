#!/usr/bin/env python3
"""OCR assets/ into tools/image_descriptions.json (basename → text)."""

from __future__ import annotations

import json
from pathlib import Path

import easyocr
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
OUT = ROOT / "tools" / "image_descriptions.json"


def main() -> None:
    reader = easyocr.Reader(["en"], gpu=False)
    files = sorted(
        p for p in ASSETS.iterdir() if p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".gif"}
    )
    descs: dict[str, str] = {}
    for i, path in enumerate(files, 1):
        try:
            img = Image.open(path)
            w, h = img.size
            # Downscale very large images for speed
            max_side = 1600
            if max(w, h) > max_side:
                scale = max_side / max(w, h)
                img = img.resize((int(w * scale), int(h * scale)))
                tmp = ROOT / "tools" / "_ocr_tmp.png"
                img.save(tmp)
                target = str(tmp)
            else:
                target = str(path)
            result = reader.readtext(target, detail=0, paragraph=True)
            text = "\n".join(str(x).strip() for x in result if str(x).strip())
            if not text:
                text = (
                    f"Image {path.name} ({w}x{h}px): no readable text detected by OCR; "
                    "likely a diagram, icon, or photo without clear typography."
                )
            else:
                text = (
                    f"OCR transcription of {path.name} ({w}x{h}px):\n\n{text}"
                )
            descs[path.name] = text
            print(f"[{i}/{len(files)}] OK {path.name} chars={len(text)}")
        except Exception as e:  # noqa: BLE001
            descs[path.name] = f"Failed to OCR {path.name}: {type(e).__name__}: {e}"
            print(f"[{i}/{len(files)}] FAIL {path.name}: {e}")

    OUT.write_text(json.dumps(descs, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp = ROOT / "tools" / "_ocr_tmp.png"
    if tmp.exists():
        tmp.unlink()
    print(f"\nWrote {len(descs)} descriptions to {OUT}")


if __name__ == "__main__":
    main()
