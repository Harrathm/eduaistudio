#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v3.9 -- Unit 11: Textbook Scanner
====================================================
Turns scanned school textbooks (Arabic or French PDF) into library
assets (U7, type reference-image), organized by LEVEL and SUBJECT:

    library/manuel/<level>/<subject>/<chapter-slug>/
        asset.json      U7 manifest (reference-image, engine blender)
        build.py       document-plate generator (plates.py)
        images.json    chapter image register (page, type, desc fr+ar)
        images/        extracted page renders or figure crops

Design rule (the library never holds a broken manifest):
the chapter skeleton is built in a STAGING area
(output/textbook-scan/<book>/<chapter>/). The agent (or the teacher)
annotates every image there -- description fr+ar + type -- and only
`finalize --install` validates everything, generates asset.json +
build.py and installs the chapter into library/, then re-indexes.

Rendering engines, in priority order:
    1. PyMuPDF (fitz)   -- best, renders any PDF page        (pip)
    2. pdftoppm        -- poppler-utils, present on most systems
    3. manual folder   -- teacher drops pre-scanned images (pages/pNNN.jpg)

Usage (from studio root):
    python engines/textbook-scanner/scan.py render <book.pdf> \
        --book svt-4scs-2010 --pages 1-400 --dpi 150
    python engines/textbook-scanner/scan.py chapter output/textbook-scan/svt-4scs-2010 \
        --slug t1-c1-fonction-reproductrice-homme --pages 6-25 \
        --title-fr "La fonction reproductrice chez l'homme" \
        --title-ar "..." --level 4eme-sciences --subject svt
    python engines/textbook-scanner/scan.py crop <book-staging> \
        --chapter <slug> --page 11 --box 8,22,92,78 --id p011-schema-1 --type schema
    python engines/textbook-scanner/scan.py annotate <book-staging> \
        --chapter <slug> --id p011-schema-1 --type schema \
        --desc-fr "Coupe de tube seminal" --desc-ar "..."
    python engines/textbook-scanner/scan.py finalize <book-staging> \
        --chapter <slug> --install --source-title "Manuel SVT ..." --source-url https://...
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LIB = os.path.join(ROOT, "library")
SCANS = os.path.join(ROOT, "output", "textbook-scan")

PAGE_RE = re.compile(r"p(\d+)\.jpg$")
VALID_TYPES = ("schema", "photo", "micrographie", "graphique", "tableau", "objet", "page")
# subject folder names must stay slugs (validated below)
SUBJECT_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")


def log(msg):
    print("scan > " + msg)


def die(msg, code=1):
    print("scan ! " + msg, file=sys.stderr)
    sys.exit(code)


# ------------------------------------------------------------------ render

def parse_pages(spec):
    """'6-25' or '6,8,10-12' or 'all' -> sorted list of ints."""
    if spec == "all":
        return None
    pages = set()
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-", 1)
            pages.update(range(int(a), int(b) + 1))
        elif part:
            pages.add(int(part))
    return sorted(pages)


def cmd_render(args):
    pdf = os.path.abspath(args.pdf)
    if not os.path.exists(pdf):
        die("PDF not found: %s" % pdf)
    staging = os.path.join(SCANS, args.book)
    pages_dir = os.path.join(staging, "pages")
    os.makedirs(pages_dir, exist_ok=True)

    wanted = parse_pages(args.pages)

    # -- engine 1: PyMuPDF
    try:
        import fitz  # PyMuPDF
        doc = fitz.open(pdf)
        total = doc.page_count
        todo = [p for p in (wanted or range(1, total + 1)) if 1 <= p <= total]
        zoom = args.dpi / 72.0
        for p in todo:
            out = os.path.join(pages_dir, "p%03d.jpg" % p)
            if os.path.exists(out) and not args.force:
                continue
            pix = doc[p - 1].get_pixmap(matrix=fitz.Matrix(zoom, zoom))
            pix.save(out)
        done = len(todo)
        doc.close()
        engine_used = "PyMuPDF"
    except ImportError:
        done, engine_used = None, None

    # -- engine 2: pdftoppm (poppler)
    if done is None:
        probe = subprocess.run(["pdftoppm", "-v"], capture_output=True, text=True)
        if probe.returncode == 0 or probe.stderr.startswith("pdftoppm"):
            todo = wanted or None
            first = todo[0] if todo else 1
            last = todo[-1] if todo else "l"
            prefix = os.path.join(pages_dir, "pg")
            cmd = ["pdftoppm", "-jpeg", "-r", str(args.dpi),
                   "-f", str(first), "-l", str(last), pdf, prefix]
            r = subprocess.run(cmd, capture_output=True, text=True)
            if r.returncode != 0:
                die("pdftoppm failed: %s" % (r.stderr or "")[:200])
            # normalize names pg-006.jpg / pg-6.jpg -> pNNN.jpg
            for f in sorted(os.listdir(pages_dir)):
                m = re.match(r"pg-?(\d+)\.jpg$", f)
                if m:
                    os.replace(os.path.join(pages_dir, f),
                               os.path.join(pages_dir, "p%03d.jpg" % int(m.group(1))))
            engine_used = "pdftoppm"
            done = len([f for f in os.listdir(pages_dir) if PAGE_RE.search(f)])
        else:
            log("no PDF renderer found (PyMuPDF or poppler pdftoppm).")
            log("fix A: pip install pymupdf")
            log("fix B: install poppler-utils")
            log("fix C: drop your own page scans as pages/pNNN.jpg then re-run "
                "'render' --check")
            done = 0

    state = {
        "book": args.book,
        "pdf": os.path.basename(pdf),
        "dpi": args.dpi,
        "pagesRendered": done,
        "engine": engine_used,
        "language": args.lang,
    }
    with open(os.path.join(staging, "scan.json"), "w", encoding="utf-8") as fh:
        json.dump(state, fh, ensure_ascii=False, indent=2)
    log("staging: %s (%s)" % (os.path.relpath(staging, ROOT), engine_used or "manual"))
    log("pages rendered: %d -> %s" % (done, os.path.relpath(pages_dir, ROOT)))
    if done == 0:
        log("next: place page scans manually, then run 'chapter'")
    else:
        log("next: create chapters with 'chapter' (page ranges from the book TOC)")


# ------------------------------------------------------------------ skeleton

def staging_paths(book_staging, slug):
    chapter = os.path.join(book_staging, "chapters", slug)
    return {
        "chapter": chapter,
        "images": os.path.join(chapter, "images"),
        "manifest": os.path.join(chapter, "images.json"),
        "asset": os.path.join(chapter, "asset.json"),
        "build": os.path.join(chapter, "build.py"),
    }


def cmd_chapter(args):
    staging = os.path.abspath(args.staging)
    scan_state = os.path.join(staging, "scan.json")
    if not os.path.exists(staging):
        die("staging folder not found: %s (run 'render' first)" % args.staging)
    if not SUBJECT_RE.match(args.subject) or not SUBJECT_RE.match(args.level):
        die("level and subject must be slugs (a-z, digits, dashes)")
    pages_dir = os.path.join(staging, "pages")
    wanted = parse_pages(args.pages)
    if not wanted:
        die("--pages is required (e.g. --pages 6-25)")
    missing = [p for p in wanted
               if not os.path.exists(os.path.join(pages_dir, "p%03d.jpg" % p))]
    if missing:
        die("page renders missing: %s%s -- render the range first"
            % (missing[:5], "..." if len(missing) > 5 else ""))

    paths = staging_paths(staging, args.slug)
    if os.path.exists(paths["chapter"]) and not args.force:
        die("chapter skeleton exists: %s (use --force to reset it)"
            % paths["slug" if "slug" in paths else "chapter"])
    os.makedirs(paths["images"], exist_ok=True)

    entries = []
    for p in wanted:
        src = os.path.join(pages_dir, "p%03d.jpg" % p)
        entry_id = "p%03d-page" % p
        dst = os.path.join(paths["images"], entry_id + ".jpg")
        shutil.copy2(src, dst)
        entries.append({
            "id": entry_id,
            "file": "images/%s.jpg" % entry_id,
            "page": p,
            "pages": [p],
            "type": "page",
            "typeAr": "",
            "desc": {"fr": "", "ar": ""},
            "size": list(_jpg_size(dst)),
        })
    manifest = {
        "chapter": args.slug,
        "count": len(entries),
        "images": entries,
        "title": {"fr": args.title_fr, "ar": args.title_ar},
        "tome": args.tome,
        "level": args.level,
        "subject": args.subject,
        "lang": args.lang,
        "origin": {"tool": "textbook-scanner v3.9", "stage": "annotation"},
    }
    with open(paths["manifest"], "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=2)
    log("chapter skeleton: %s (%d pages, level=%s subject=%s)"
        % (os.path.relpath(paths["chapter"], ROOT), len(entries),
           args.level, args.subject))
    log("next: crop figures with 'crop' (or keep whole pages), then annotate")


def _jpg_size(path):
    """(w, h) from a JPEG SOF header -- stdlib only."""
    with open(path, "rb") as fh:
        data = fh.read(64 * 1024)
    i = 2
    while i < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2, 0xC3):
            h = (data[i + 5] << 8) | data[i + 6]
            w = (data[i + 7] << 8) | data[i + 8]
            return w, h
        if i + 3 < len(data):
            seg = (data[i + 2] << 8) | data[i + 3]
            i += 2 + seg
        else:
            break
    return 0, 0


# ------------------------------------------------------------------ crop

def cmd_crop(args):
    staging = os.path.abspath(args.staging)
    paths = staging_paths(staging, args.chapter)
    if not os.path.exists(paths["manifest"]):
        die("chapter skeleton not found -- run 'chapter' first")
    src = os.path.join(staging, "pages", "p%03d.jpg" % args.page)
    if not os.path.exists(src):
        die("page render missing: p%03d.jpg (render it first)" % args.page)
    x0, y0, x1, y1 = [float(v) for v in args.box.split(",")]
    if not (0 <= x0 < x1 <= 100 and 0 <= y0 < y1 <= 100):
        die("box must be percentages x0,y0,x1,y1 within 0..100")
    try:
        from PIL import Image
    except ImportError:
        die("crop needs Pillow: pip install pillow")
    with Image.open(src) as im:
        w, h = im.size
        region = im.crop((int(w * x0 / 100), int(h * y0 / 100),
                          int(w * x1 / 100), int(h * y1 / 100)))
        os.makedirs(paths["images"], exist_ok=True)
        dst = os.path.join(paths["images"], args.id + ".jpg")
        region.save(dst, quality=92)
        size = region.size
    manifest = _load_manifest(paths["manifest"])
    manifest["images"] = [e for e in manifest["images"] if e["id"] != args.id]
    manifest["images"].append({
        "id": args.id,
        "file": "images/%s.jpg" % args.id,
        "page": args.page,
        "pages": [args.page],
        "type": args.type,
        "typeAr": "",
        "desc": {"fr": "", "ar": ""},
        "size": list(size),
        "crop": {"box": [x0, y0, x1, y1], "from": "p%03d.jpg" % args.page},
    })
    manifest["count"] = len(manifest["images"])
    _save_manifest(paths["manifest"], manifest)
    log("cropped %s (page %d, box %s%%) -> %s"
        % (args.id, args.page, args.box, os.path.relpath(dst, ROOT)))
    log("next: annotate it: scan.py annotate ... --id %s --type schema "
        "--desc-fr ... --desc-ar ..." % args.id)


def _load_manifest(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def _save_manifest(path, data):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)


# ------------------------------------------------------------------ annotate

TYPE_AR = {
    "schema": "مخطط",
    "photo": "صورة",
    "micrographie": "مجهرية",
    "graphique": "رسم بياني",
    "tableau": "جدول",
    "objet": "موضوع",
    "page": "صفحة",
}


def cmd_annotate(args):
    staging = os.path.abspath(args.staging)
    paths = staging_paths(staging, args.chapter)
    if not os.path.exists(paths["manifest"]):
        die("chapter skeleton not found -- run 'chapter' first")
    if args.type not in VALID_TYPES:
        die("type must be one of: %s" % ", ".join(VALID_TYPES))
    manifest = _load_manifest(paths["manifest"])
    entry = next((e for e in manifest["images"] if e["id"] == args.id), None)
    if entry is None:
        die("image id not found: %s" % args.id)
    if args.desc_fr:
        entry["desc"]["fr"] = args.desc_fr
    if args.desc_ar:
        entry["desc"]["ar"] = args.desc_ar
    entry["type"] = args.type
    entry["typeAr"] = TYPE_AR.get(args.type, "")
    if args.delete:
        manifest["images"] = [e for e in manifest["images"] if e["id"] != args.id]
        img = os.path.join(paths["chapter"], entry["file"])
        if os.path.exists(img):
            os.remove(img)
        manifest["count"] = len(manifest["images"])
        log("deleted %s" % args.id)
    else:
        if not entry["desc"]["fr"] or not entry["desc"]["ar"]:
            log("warning: desc fr/ar still incomplete for %s" % args.id)
    _save_manifest(paths["manifest"], manifest)
    log("annotated %s: type=%s desc.fr=%s" % (args.id, entry["type"],
                                              entry["desc"]["fr"][:40]))


# ------------------------------------------------------------------ finalize

BUILD_TEMPLATE = '''# -*- coding: utf-8 -*-
"""U9/U11 -- document plate generator for chapter "%(slug)s".

Renders any image of this chapter as an EDUAI document plate
(reference plate builder from engines/blender/library/plates.py).

Usage:
    blender --background --python build.py -- --list
    blender --background --python build.py -- --preview
    blender --background --python build.py -- --image <id> --preview
"""
import argparse
import json
import sys
from pathlib import Path

import bpy


def studio_root():
    for p in Path(__file__).resolve().parents:
        if (p / "engines" / "blender" / "library" / "plates.py").exists():
            return p
    raise SystemExit("[eduai] studio root not found")


ROOT = studio_root()
sys.path.insert(0, str(ROOT / "engines" / "blender"))

from eduai_materials import render_still  # noqa: E402
from library.plates import build_reference_plate, setup_plate_scene  # noqa: E402

HERE = Path(__file__).resolve().parent
MANIFEST = json.loads((HERE / "images.json").read_text(encoding="utf-8"))


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser()
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--image", default=None)
    parser.add_argument("--animate", action="store_true")
    parser.add_argument("--preview", action="store_true")
    parser.add_argument("--engine", choices=("eevee", "cycles"),
                        default="eevee")
    parser.add_argument("--res", type=int, default=100)
    args = parser.parse_args(argv)

    images = MANIFEST["images"]
    if args.list:
        print("%%d images -- %%s" %% (MANIFEST["count"], MANIFEST["chapter"]))
        for i, img in enumerate(images, 1):
            print("  %%3d. %%-26s p.%%-4d %%-12s %%s" %% (
                i, img["id"], img["page"], img["type"], img["desc"]["fr"]))
        return

    if args.image is None:
        img = images[0]
    else:
        img = next((x for x in images if x["id"] == args.image), None)
        if img is None and args.image.isdigit():
            idx = int(args.image) - 1
            img = images[idx] if 0 <= idx < len(images) else None
        if img is None:
            raise SystemExit("[eduai] unknown image: %%s (use --list)" %% args.image)

    objects = build_reference_plate(
        image_path=str(HERE / img["file"]),
        caption=img["desc"]["fr"],
        page=img["page"],
        animate=args.animate,
    )
    setup_plate_scene(objects, animate=args.animate)

    blend = HERE / ("%%s.blend" %% img["id"])
    bpy.ops.wm.save_as_mainfile(filepath=str(blend))
    print("[eduai] plate: %%s (p.%%d) -- %%d objects -> %%s"
          %% (img["id"], img["page"], len(objects), blend.name))

    if args.preview:
        render_still(HERE / ("%%s-preview.png" %% img["id"]),
                     engine=args.engine, resolution_scale=args.res)


if __name__ == "__main__":
    main()
'''


def _asset_id(chapter, level):
    """Legacy convention: t1-c1-... -> manuel-t1c1-images ; other levels get
    the level segment in the id so ids never collide across books."""
    core = "".join(chapter.split("-")[:2]).replace("-", "")
    if level == "4eme-sciences":
        return "manuel-%s-images" % core
    return "manuel-%s-%s-images" % (level, core)


def cmd_finalize(args):
    staging = os.path.abspath(args.staging)
    paths = staging_paths(staging, args.chapter)
    if not os.path.exists(paths["manifest"]):
        die("chapter skeleton not found -- run 'chapter' first")
    manifest = _load_manifest(paths["manifest"])

    problems = []
    if not manifest.get("images"):
        problems.append("no images in the manifest")
    for e in manifest["images"]:
        if not e["desc"].get("fr") or not e["desc"].get("ar"):
            problems.append("image %s: desc fr/ar incomplete" % e["id"])
        if not os.path.exists(os.path.join(paths["chapter"], e["file"])):
            problems.append("image file missing: %s" % e["file"])
        if e.get("type") == "page" and not args.allow_pages:
            problems.append("image %s is a whole page -- crop it to a figure "
                            "(or pass --allow-pages to keep full pages)" % e["id"])
    if problems:
        die("annotation incomplete (%d problem(s)):\n  - %s"
            % (len(problems), "\n  - ".join(problems)))

    level, subject = manifest["level"], manifest["subject"]
    if not args.install:
        log("validation OK -- re-run with --install to move into library/")
        return 0

    dest = os.path.join(LIB, "manuel", level, subject, args.chapter)
    if os.path.exists(dest) and not args.force:
        die("destination exists (use --force to overwrite): %s"
            % os.path.relpath(dest, ROOT))

    # generate asset.json + build.py
    asset = {
        "$schema": "../../../../schemas/asset.manifest.schema.json",
        "id": _asset_id(args.chapter, level),
        "title": {"fr": manifest["title"]["fr"], "ar": manifest["title"]["ar"]},
        "domain": "manuel",
        "chapter": args.chapter,
        "type": "reference-image",
        "engine": "blender",
        "version": "1.0.0",
        "status": "draft",
        "style": "hybrid",
        "level": [level],
        "subject": subject,
        "language": manifest.get("lang", "fr"),
        "curriculum": "Manuel scolaire -- %s" % (args.source_title or manifest["title"]["fr"]),
        "tags": ["manuel-scolaire", "reference-visuelle", subject, level],
        "builder": {
            "file": "build.py",
            "library": "engines/blender/library/plates.py",
            "function": "build_reference_plate",
            "params": {"plate_width": 10.0, "emission_strength": 1.0},
            "buildCommand": "blender --background --python build.py -- --preview --engine cycles",
        },
        "files": {"build": "build.py", "manifest": "images.json"},
        "images": {
            "manifest": "images.json",
            "dir": "images",
            "count": len(manifest["images"]),
        },
        "reuseFor": [
            {"video": re.sub(r"^t\d+-c\d+-", "", args.chapter),
             "roles": ["plaque document -- montrer la figure du manuel a l'ecran",
                       "reference de verite pour reconstruire le schema"]}
        ],
        "sources": [{
            "title": args.source_title or ("Manuel scolaire -- %s"
                                            % manifest["title"]["fr"]),
            "url": args.source_url or "https://www.example.org/",
        }],
        "review": {"status": "pending", "reviewer": "scientific-reviewer"},
        "origin": {
            "tool": "engines/textbook-scanner v3.9",
            "scanned": True,
            "language": manifest.get("lang", "fr"),
        },
    }
    with open(paths["asset"], "w", encoding="utf-8") as fh:
        json.dump(asset, fh, ensure_ascii=False, indent=2)
    with open(paths["build"], "w", encoding="utf-8") as fh:
        fh.write(BUILD_TEMPLATE % {"slug": args.chapter})

    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.copytree(paths["chapter"], dest, dirs_exist_ok=bool(args.force))
    log("installed: %s (%d images)" % (os.path.relpath(dest, ROOT),
                                       len(manifest["images"])))

    # gate: library validation + index
    r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "library.py"),
                         "validate"], capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout[-1500:])
        die("library.py validate FAILED -- the chapter was copied but the "
            "manifest needs fixes; edit it then re-run finalize --install --force")
    r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "library.py"),
                         "index"], capture_output=True, text=True)
    print(r.stdout.strip().splitlines()[-1] if r.stdout else r.stderr[-300:])
    log("next: scientific-reviewer gate, then status review->validated "
        "(library.py list --level %s)" % level)
    return 0


# ------------------------------------------------------------------ status

def cmd_status(args):
    staging = os.path.abspath(args.staging)
    scan_state = os.path.join(staging, "scan.json")
    if os.path.exists(scan_state):
        with open(scan_state, encoding="utf-8") as fh:
            s = json.load(fh)
        log("book: %s (engine=%s, %s pages rendered)"
            % (s.get("book"), s.get("engine"), s.get("pagesRendered")))
    chapters_dir = os.path.join(staging, "chapters")
    if not os.path.isdir(chapters_dir):
        log("no chapters yet")
        return 0
    for slug in sorted(os.listdir(chapters_dir)):
        mpath = os.path.join(chapters_dir, slug, "images.json")
        if not os.path.exists(mpath):
            continue
        m = _load_manifest(mpath)
        imgs = m.get("images", [])
        done = sum(1 for e in imgs if e["desc"].get("fr") and e["desc"].get("ar"))
        installed = os.path.exists(os.path.join(LIB, "manuel", m.get("level", ""),
                                               m.get("subject", ""), slug))
        log("chapter %-44s pages=%-3d annotated=%-3d/%-3d installed=%s"
            % (slug, len(imgs), done, len(imgs), "yes" if installed else "no"))
    return 0


def main():
    ap = argparse.ArgumentParser(description="EDUAI textbook scanner (U11)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("render", help="render PDF pages into a staging area")
    p.add_argument("pdf")
    p.add_argument("--book", required=True, help="staging slug, e.g. svt-4scs-2010")
    p.add_argument("--pages", default="all", help="e.g. 1-400 or 6,8,10-12")
    p.add_argument("--dpi", type=int, default=150)
    p.add_argument("--lang", default="fr", choices=("ar", "fr"))
    p.add_argument("--force", action="store_true")
    p.set_defaults(func=cmd_render)

    p = sub.add_parser("chapter", help="create a chapter skeleton in staging")
    p.add_argument("staging")
    p.add_argument("--slug", required=True, help="e.g. t1-c1-fonction-reproductrice-homme")
    p.add_argument("--pages", required=True)
    p.add_argument("--title-fr", required=True)
    p.add_argument("--title-ar", required=True)
    p.add_argument("--tome", default="t1")
    p.add_argument("--level", required=True, help="e.g. 4eme-sciences")
    p.add_argument("--subject", required=True, help="e.g. svt")
    p.add_argument("--lang", default="fr", choices=("ar", "fr"))
    p.add_argument("--force", action="store_true")
    p.set_defaults(func=cmd_chapter)

    p = sub.add_parser("crop", help="crop a figure from a rendered page")
    p.add_argument("staging")
    p.add_argument("--chapter", required=True)
    p.add_argument("--page", type=int, required=True)
    p.add_argument("--box", required=True, help="percent x0,y0,x1,y1 (0..100)")
    p.add_argument("--id", required=True, help="e.g. p011-schema-1")
    p.add_argument("--type", default="schema", choices=VALID_TYPES)
    p.set_defaults(func=cmd_crop)

    p = sub.add_parser("annotate", help="set type + descriptions for an image")
    p.add_argument("staging")
    p.add_argument("--chapter", required=True)
    p.add_argument("--id", required=True)
    p.add_argument("--type", default="schema", choices=VALID_TYPES)
    p.add_argument("--desc-fr", default=None)
    p.add_argument("--desc-ar", default=None)
    p.add_argument("--delete", action="store_true", help="drop the image")
    p.set_defaults(func=cmd_annotate)

    p = sub.add_parser("finalize", help="validate annotations, install into library/")
    p.add_argument("staging")
    p.add_argument("--chapter", required=True)
    p.add_argument("--install", action="store_true")
    p.add_argument("--allow-pages", action="store_true",
                   help="accept full-page images (scanned books)")
    p.add_argument("--source-title", default=None)
    p.add_argument("--source-url", default=None)
    p.add_argument("--force", action="store_true")
    p.set_defaults(func=cmd_finalize)

    p = sub.add_parser("status", help="annotation progress per chapter")
    p.add_argument("staging")
    p.set_defaults(func=cmd_status)

    args = ap.parse_args()
    sys.exit(args.func(args) or 0)


if __name__ == "__main__":
    main()
