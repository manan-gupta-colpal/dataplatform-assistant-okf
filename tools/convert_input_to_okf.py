#!/usr/bin/env python3
"""Convert Office documents in ./source-documents into an OKF v0.3 bundle at repo root.

Conformance target (from https://github.com/open-knowledge-format/open-knowledge-format):
  - SPEC.md §3 bundle structure, §4 concept frontmatter, §5 provenance/trust/lifecycle, §8 index.md
  - Does NOT write log.md (repo choice; OKF allows omitting it).
"""

from __future__ import annotations

import hashlib
import re
import shutil
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote
from xml.etree import ElementTree as ET

from docx import Document
from openpyxl import load_workbook
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "source-documents"
OUTPUT = ROOT
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
ACTOR = "cursor/composer"

# Bundle dirs we own; never wipe source-documents, tools, .cursor, .git, etc.
BUNDLE_DIRS = ("policies", "playbooks", "references", "assets")
BUNDLE_ROOT_FILES = ("index.md",)


def slugify(name: str) -> str:
    s = name.lower()
    s = re.sub(r"\.[^.]+$", "", s)
    s = s.replace("&", " and ")
    s = re.sub(r"[^a-z0-9]+", "-", s)
    s = re.sub(r"-{2,}", "-", s).strip("-")
    return s[:80] or "untitled"


def classify(filename: str) -> tuple[str, str, list[str]]:
    """Return (directory, type, tags) from filename heuristics only."""
    n = filename.lower()
    tags: list[str] = []

    if "archived" in n or "old_don_t_use" in n or "old_don't_use" in n:
        tags.append("archived")
    if "draft" in n:
        tags.append("draft")

    if any(k in n for k in ("spicy mint", "release deck", "release template", "workshop")):
        return "references", "Reference", tags + ["spicy-mint", "presentation"]
    if any(
        k in n
        for k in (
            "architecture",
            "domain hierarchy",
            "data dictionary",
            "standards index",
            "analyst usage",
            "evaluator",
            "sigma role",
        )
    ):
        return "references", "Reference", tags + ["reference"]
    if any(k in n for k in ("standard", "linting", "handbook", "technology selection", "raw layer")):
        return "policies", "Policy", tags + ["policy", "standard"]
    if any(
        k in n
        for k in (
            "provisioning",
            "setup",
            "migration",
            "prerequisite",
            "access and roles",
            "dockerfile",
            "airflow",
        )
    ):
        return "playbooks", "Playbook", tags + ["playbook"]
    if filename.lower().endswith((".xlsx", ".pptx")):
        return "references", "Reference", tags + ["reference"]
    return "references", "Reference", tags + ["document"]


def status_for(filename: str, tags: list[str]) -> str | None:
    n = filename.lower()
    if "archived" in n or "old_don_t_use" in n:
        return "deprecated"
    if "draft" in n or "template" in n:
        return "draft"
    return None


def extract_media(src: Path, dest_dir: Path) -> list[str]:
    """Copy word/ppt/xl media/* out of the OpenXML zip into dest_dir. Return relative asset paths."""
    dest_dir.mkdir(parents=True, exist_ok=True)
    assets: list[str] = []
    try:
        with zipfile.ZipFile(src) as zf:
            for info in zf.infolist():
                p = info.filename.replace("\\", "/")
                if "/media/" not in p or info.is_dir():
                    continue
                name = Path(p).name
                if info.file_size < 32:
                    continue
                out_name = f"{slugify(src.name)}__{name}"
                out_path = dest_dir / out_name
                with zf.open(info) as inp, open(out_path, "wb") as out:
                    shutil.copyfileobj(inp, out)
                assets.append(f"assets/{out_name}")
    except zipfile.BadZipFile:
        pass
    return assets


def extract_external_links(src: Path) -> list[str]:
    links: list[str] = []
    try:
        with zipfile.ZipFile(src) as zf:
            for name in zf.namelist():
                if not name.endswith(".rels"):
                    continue
                raw = zf.read(name)
                try:
                    root = ET.fromstring(raw)
                except ET.ParseError:
                    continue
                for rel in root:
                    target = rel.attrib.get("Target", "")
                    mode = rel.attrib.get("TargetMode", "")
                    if mode == "External" and target and not target.startswith("mailto:"):
                        links.append(target)
    except zipfile.BadZipFile:
        pass
    seen = set()
    out = []
    for u in links:
        if u not in seen:
            seen.add(u)
            out.append(u)
    return out


def extract_docx(path: Path) -> str:
    doc = Document(str(path))
    parts: list[str] = []
    for p in doc.paragraphs:
        t = p.text.strip()
        if not t:
            continue
        style = (p.style.name or "") if p.style else ""
        if style.startswith("Heading"):
            level = "".join(ch for ch in style if ch.isdigit()) or "1"
            parts.append("#" * int(level) + " " + t)
        else:
            parts.append(t)
    for table in doc.tables:
        rows = []
        for row in table.rows:
            cells = [" ".join(c.text.split()) for c in row.cells]
            rows.append(cells)
        if not rows:
            continue
        header = rows[0]
        parts.append("| " + " | ".join(header) + " |")
        parts.append("| " + " | ".join(["---"] * len(header)) + " |")
        for r in rows[1:]:
            r = (r + [""] * len(header))[: len(header)]
            parts.append("| " + " | ".join(r) + " |")
        parts.append("")
    return "\n\n".join(parts).strip()


def extract_pptx(path: Path) -> str:
    prs = Presentation(str(path))
    slides_out: list[str] = []
    for i, slide in enumerate(prs.slides, 1):
        chunks: list[str] = []
        for shape in slide.shapes:
            if shape.has_text_frame:
                for para in shape.text_frame.paragraphs:
                    text = "".join(run.text for run in para.runs).strip()
                    if text:
                        chunks.append(text)
            if shape.shape_type == MSO_SHAPE_TYPE.TABLE:
                table = shape.table
                rows = []
                for row in table.rows:
                    rows.append([" ".join(c.text.split()) for c in row.cells])
                if rows:
                    header = rows[0]
                    chunks.append("| " + " | ".join(header) + " |")
                    chunks.append("| " + " | ".join(["---"] * len(header)) + " |")
                    for r in rows[1:]:
                        r = (r + [""] * len(header))[: len(header)]
                        chunks.append("| " + " | ".join(r) + " |")
        if slide.has_notes_slide and slide.notes_slide.notes_text_frame:
            notes = slide.notes_slide.notes_text_frame.text.strip()
            if notes:
                chunks.append(f"_Notes:_ {notes}")
        if chunks:
            body = "\n\n".join(chunks)
            slides_out.append(f"## Slide {i}\n\n{body}")
    return "\n\n".join(slides_out).strip()


def extract_xlsx(path: Path) -> str:
    wb = load_workbook(str(path), data_only=True, read_only=True)
    parts: list[str] = []
    for sheet in wb.sheetnames:
        ws = wb[sheet]
        rows = []
        for i, row in enumerate(ws.iter_rows(values_only=True)):
            if i > 200:
                rows.append(["…", f"(truncated after 200 rows on sheet {sheet})"])
                break
            vals = [("" if v is None else str(v).replace("\n", " ")) for v in row]
            if any(v.strip() for v in vals):
                rows.append(vals)
        if not rows:
            continue
        width = max(len(r) for r in rows)
        norm = [(r + [""] * width)[:width] for r in rows]
        header = norm[0]
        parts.append(f"## Sheet: {sheet}")
        parts.append("| " + " | ".join(header) + " |")
        parts.append("| " + " | ".join(["---"] * width) + " |")
        for r in norm[1:]:
            parts.append("| " + " | ".join(r) + " |")
        parts.append("")
    wb.close()
    return "\n".join(parts).strip()


def yaml_quote(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def write_concept(
    *,
    out_path: Path,
    concept_type: str,
    title: str,
    description: str,
    tags: list[str],
    source_name: str,
    source_id: str,
    body: str,
    assets: list[str],
    links: list[str],
    status: str | None,
) -> None:
    tags_yaml = "[" + ", ".join(tags) + "]" if tags else "[]"
    fm = [
        "---",
        f"type: {concept_type}",
        f"title: {yaml_quote(title)}",
        f"description: {yaml_quote(description)}",
        f"tags: {tags_yaml}",
        f'generated: {{ by: "{ACTOR}", at: "{NOW}" }}',
    ]
    if status:
        fm.append(f"status: {status}")
    fm.append("sources:")
    fm.append(f"  - id: {source_id}")
    fm.append(f"    resource: {yaml_quote('file://source-documents/' + source_name)}")
    fm.append(f"    title: {yaml_quote(source_name)}")
    fm.append("---")
    fm.append("")

    intro = (
        f"This concept was extracted from the source Office document "
        f"`{source_name}` in `source-documents/`.[^{source_id}]\n"
    )
    if status == "deprecated":
        intro += "\nThis source is marked archived or superseded in its filename; treat it as historical.\n"
    if status == "draft":
        intro += "\nThis source is a draft or template; content may be incomplete.\n"

    sections = [intro, "# Content", "", body if body else "_No extractable text was found in this file._", ""]

    if assets:
        sections.append("# Extracted assets")
        sections.append("")
        sections.append(
            "Media files pulled from the OpenXML package "
            "(`word/media`, `ppt/media`, or `xl/media`). "
            "Plain-language descriptions of these images are added under "
            "`# Image descriptions` after vision conversion."
        )
        sections.append("")
        for a in assets:
            rel = "../" + a
            sections.append(f"- [{Path(a).name}]({quote(rel, safe='/')})")
        sections.append("")

    if links:
        sections.append("# External links found in the source")
        sections.append("")
        for u in links[:50]:
            sections.append(f"- {u}")
        if len(links) > 50:
            sections.append(f"- … and {len(links) - 50} more")
        sections.append("")

    sections.append(f"[^{source_id}]: {source_name}")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(fm + sections) + "\n", encoding="utf-8")


def clear_bundle_outputs() -> None:
    for name in BUNDLE_DIRS:
        path = OUTPUT / name
        if path.exists():
            shutil.rmtree(path, ignore_errors=True)
    for name in BUNDLE_ROOT_FILES:
        path = OUTPUT / name
        if path.exists():
            path.unlink()
    # Explicitly never write log.md
    log = OUTPUT / "log.md"
    if log.exists():
        log.unlink()


def main() -> None:
    if not INPUT.exists():
        raise SystemExit(f"missing input folder: {INPUT}")

    clear_bundle_outputs()
    assets_dir = OUTPUT / "assets"
    assets_dir.mkdir(exist_ok=True)

    concepts: list[dict] = []
    files = sorted(INPUT.iterdir(), key=lambda p: p.name.lower())
    for src in files:
        if not src.is_file():
            continue
        if src.suffix.lower() not in {".docx", ".pptx", ".xlsx"}:
            continue

        directory, concept_type, tags = classify(src.name)
        status = status_for(src.name, tags)
        concept_id = slugify(src.name)
        digest = hashlib.sha1(src.name.encode()).hexdigest()[:6]
        filename = f"{concept_id}-{digest}.md"
        rel_concept = f"{directory}/{filename}"
        out_path = OUTPUT / rel_concept
        source_id = f"src-{digest}"

        if src.suffix.lower() == ".docx":
            body = extract_docx(src)
        elif src.suffix.lower() == ".pptx":
            body = extract_pptx(src)
        else:
            body = extract_xlsx(src)

        assets = extract_media(src, assets_dir)
        links = extract_external_links(src)

        title = re.sub(r"\.[^.]+$", "", src.name).strip()
        description = f"Knowledge extracted from {src.name}."
        if len(body) > 120_000:
            body = body[:120_000] + "\n\n…\n\n_Body truncated at 120000 characters during conversion._"

        write_concept(
            out_path=out_path,
            concept_type=concept_type,
            title=title,
            description=description,
            tags=tags,
            source_name=src.name,
            source_id=source_id,
            body=body,
            assets=assets,
            links=links,
            status=status,
        )
        concepts.append(
            {
                "dir": directory,
                "type": concept_type,
                "title": title,
                "description": description,
                "rel": rel_concept,
                "filename": filename,
                "assets": len(assets),
                "links": len(links),
                "status": status or "stable",
            }
        )
        print(
            f"OK  {src.name} -> {rel_concept} "
            f"(assets={len(assets)}, links={len(links)}, status={status or 'stable'})"
        )

    by_dir: dict[str, list[dict]] = {}
    for c in concepts:
        by_dir.setdefault(c["dir"], []).append(c)

    dir_titles = {
        "policies": "Policies",
        "playbooks": "Playbooks",
        "references": "References",
    }
    dir_blurbs = {
        "policies": "Standards, handbooks, and policy documents extracted from source-documents.",
        "playbooks": "Procedures, setup guides, and migration playbooks extracted from source-documents.",
        "references": "Architecture overviews, decks, dictionaries, and other reference material.",
    }

    for d, items in sorted(by_dir.items()):
        lines = [f"# {dir_titles.get(d, d.title())}", ""]
        for c in sorted(items, key=lambda x: x["title"].lower()):
            lines.append(f"* [{c['title']}]({c['filename']}) - {c['description']}")
        lines.append("")
        (OUTPUT / d / "index.md").write_text("\n".join(lines), encoding="utf-8")

    root = [
        "---",
        'okf_version: "0.3"',
        'title: "Data Platform Assistant Knowledge"',
        'description: "OKF v0.3 bundle for CP data-platform standards, playbooks, and references, generated from Office documents in source-documents/ with image text descriptions embedded in concept Markdown."',
        "---",
        "",
        "# Data Platform Assistant Knowledge",
        "",
        "Open Knowledge Format v0.3 bundle. Original Office files live in [`source-documents/`](source-documents/).",
        "Concepts are Markdown with YAML frontmatter under `policies/`, `playbooks/`, and `references/`.",
        "",
    ]
    for d in ("policies", "playbooks", "references"):
        if d in by_dir:
            root.append(f"* [{dir_titles[d]}]({d}/index.md) - {dir_blurbs[d]}")
    if any(True for _ in assets_dir.iterdir()):
        root.append(
            "* `assets/` - Media extracted from OpenXML packages; described in concept `# Image descriptions` sections."
        )
    root.append(
        "* `source-documents/` - Original `.docx` / `.pptx` / `.xlsx` inputs (not Markdown)."
    )
    root.append("")
    (OUTPUT / "index.md").write_text("\n".join(root), encoding="utf-8")

    # Ensure no log.md
    log = OUTPUT / "log.md"
    if log.exists():
        log.unlink()

    print(f"\nWrote {len(concepts)} concepts into {OUTPUT} (no log.md)")


if __name__ == "__main__":
    main()
