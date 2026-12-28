#!/usr/bin/env python3
"""Remove logos/icons/duplicates from an OKF bundle assets/ folder."""

from __future__ import annotations

import argparse
import hashlib
import re
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote

from PIL import Image

ROOT = Path(__file__).resolve().parents[4]  # okf project root (.cursor/skills/<skill>/scripts/)


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def edge_avg(im: Image.Image) -> float:
    w, h = im.size
    px = im.load()
    edges = []
    step_x = max(1, w // 16)
    step_y = max(1, h // 16)
    for x in range(0, w, step_x):
        edges.append(px[x, 0])
        edges.append(px[x, h - 1])
    for y in range(0, h, step_y):
        edges.append(px[0, y])
        edges.append(px[w - 1, y])
    return sum(sum(c) for c in edges) / (3 * len(edges))


def solid_ratio(im: Image.Image, thresh: int = 28) -> float:
    """Fraction of pixels that are near-black or near-white."""
    small = im.copy()
    small.thumbnail((96, 96))
    data = list(small.getdata())
    n = len(data) or 1
    solid = 0
    for r, g, b in data:
        if r <= thresh and g <= thresh and b <= thresh:
            solid += 1
        elif r >= 255 - thresh and g >= 255 - thresh and b >= 255 - thresh:
            solid += 1
    return solid / n


def unique_colors(im: Image.Image) -> int:
    small = im.copy()
    small.thumbnail((48, 48))
    return len({tuple(c) for c in small.getdata()})


def classify_logo(p: Path) -> tuple[bool, str]:
    size = p.stat().st_size
    if size <= 3000:
        return True, f"tiny_bytes:{size}"
    try:
        with Image.open(p) as raw:
            im = raw.convert("RGB")
            w, h = im.size
    except Exception as e:  # noqa: BLE001
        return False, f"unreadable:{e}"

    area = w * h
    aspect = max(w, h) / max(1, min(w, h))
    colors = unique_colors(im)
    edge = edge_avg(im)
    solid = solid_ratio(im)

    if h <= 20:
        return True, f"strip:{w}x{h}"
    if h <= 50 and w >= h * 2:
        return True, f"banner:{w}x{h}"
    if area <= 100_000:
        return True, f"small_area:{w}x{h}"
    if colors <= 8:
        return True, f"near_blank_colors:{colors}"
    # square tool icon tiles (Terraform/Python/Docker/Airflow/BigQuery/Atlan)
    if aspect <= 1.15 and max(w, h) <= 700 and edge < 55:
        return True, f"square_dark_tile:{w}x{h}:edge={edge:.0f}"
    if aspect <= 1.15 and max(w, h) <= 700 and colors <= 80 and size < 100_000:
        return True, f"square_simple_tile:{w}x{h}:colors={colors}"
    # large padded logo/icon on black (PowerPoint often exports 2048x2048)
    if aspect <= 1.05 and min(w, h) >= 900 and solid >= 0.82:
        return True, f"padded_solid_square:{w}x{h}:solid={solid:.2f}"
    if aspect <= 1.05 and min(w, h) >= 1024 and size < 220_000 and solid >= 0.70:
        return True, f"large_square_light_file:{w}x{h}:bytes={size}"
    # short/wide brand marks (KPMG, Atlan wordmark, team cards)
    if aspect >= 2.0 and h <= 500 and solid >= 0.55 and size < 80_000:
        return True, f"wide_logo_on_solid:{w}x{h}:solid={solid:.2f}"
    if aspect >= 2.0 and h <= 280 and colors <= 80 and (edge < 40 or size < 25_000):
        return True, f"wordmark:{w}x{h}"
    # team profile / brand cards: short-wide, moderate size, not a dense screenshot
    if aspect >= 2.0 and h <= 280 and size < 180_000 and colors <= 700 and edge > 150:
        if solid < 0.35:
            return True, f"brand_card:{w}x{h}"
    return False, f"keep:{w}x{h}:colors={colors}:solid={solid:.2f}"


def prefer_rank(p: Path) -> tuple:
    n = p.name.lower()
    prefer = 0 if any(
        k in n
        for k in (
            "architecture",
            "airflow-standards",
            "dockerfile",
            "snowflake-key",
            "lab-provision",
            "handbook",
            "raw-layer",
        )
    ) else 1
    return (prefer, len(n), n)


def rewrite_markdown(bundle: Path, redirect: dict[str, str]) -> None:
    link_re = re.compile(r"(\[[^\]]*\]\()(\.\./assets/|assets/)([^)\s]+)(\))")
    for md in bundle.rglob("*.md"):
        text = md.read_text(encoding="utf-8")
        original = text

        def repl(m: re.Match[str]) -> str:
            prefix, root, name, suffix = m.group(1), m.group(2), m.group(3), m.group(4)
            fname = Path(unquote(name.split("#", 1)[0])).name
            if fname not in redirect:
                return m.group(0)
            new = redirect[fname]
            if not new:
                return ""
            return f"[{new}]({root}{new})"

        text = link_re.sub(repl, text)
        text = re.sub(r"(?m)^-\s*$\n?", "", text)
        text = re.sub(r"\n{3,}", "\n\n", text)
        if text != original:
            md.write_text(text, encoding="utf-8")

    index = bundle / "index.md"
    if index.exists():
        kept = len(list((bundle / "assets").glob("*"))) if (bundle / "assets").exists() else 0
        t = index.read_text(encoding="utf-8")
        t2 = re.sub(
            r"\* `assets/` - .*",
            f"* `assets/` - Diagrams/screenshots after logo & duplicate cleanup ({kept} files).",
            t,
        )
        if t2 != t:
            index.write_text(t2, encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--bundle", default="output", help="OKF bundle root relative to project")
    ap.add_argument(
        "--purge-named",
        nargs="*",
        default=[],
        help="Extra asset basenames to delete after heuristic pass",
    )
    args = ap.parse_args()

    bundle = (ROOT / args.bundle).resolve()
    assets = bundle / "assets"
    if not assets.is_dir():
        raise SystemExit(f"missing assets dir: {assets}")

    files = [p for p in assets.iterdir() if p.is_file()]
    by_hash: dict[str, list[Path]] = defaultdict(list)
    for p in files:
        by_hash[sha256(p)].append(p)

    canonical = {h: sorted(ps, key=prefer_rank)[0] for h, ps in by_hash.items()}
    redirect: dict[str, str] = {}
    remove: list[tuple[Path, str]] = []
    keep: set[Path] = set()

    for h, ps in by_hash.items():
        canon = canonical[h]
        is_logo, reason = classify_logo(canon)
        if is_logo:
            for p in ps:
                remove.append((p, f"logo:{reason}"))
                redirect[p.name] = ""
            continue
        keep.add(canon)
        for p in ps:
            if p == canon:
                redirect[p.name] = canon.name
            else:
                remove.append((p, f"duplicate_of:{canon.name}"))
                redirect[p.name] = canon.name

    # explicit purges (vision-confirmed leftovers)
    for name in args.purge_named:
        p = assets / Path(name).name
        if p.exists():
            remove.append((p, "purge_named"))
            redirect[p.name] = ""
            keep.discard(p)

    seen = set()
    for p, reason in remove:
        if p in seen:
            continue
        seen.add(p)
        if p.exists():
            p.unlink()
            print(f"DEL  {p.name}  ({reason})")

    rewrite_markdown(bundle, redirect)
    kept_n = len([p for p in assets.iterdir() if p.is_file()])
    print(f"before={len(files)} removed={len(seen)} kept={kept_n}")


if __name__ == "__main__":
    main()
