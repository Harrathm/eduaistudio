#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EDUAI Motion Studio v2.8 — CLI de la banque d'images du manuel (U9).

482 images extraites du manuel SVT 4ème Sciences expérimentales (CNP
Tunisie 2010), rattachées à leurs pages, classées par type et décrites en
français et en arabe — prêtes à devenir des « plaques document » EDUAI.

Aucune dépendance externe — Python 3.9+.

Exemples:
    python scripts/manuel_images.py list
    python scripts/manuel_images.py list --theme t5 --type micrographie
    python scripts/manuel_images.py list --q spermato
    python scripts/manuel_images.py list --page 34
    python scripts/manuel_images.py info p034-0092-schema
    python scripts/manuel_images.py stats
    python scripts/manuel_images.py plate p034-0092-schema --to output/lecon-1/assets
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIBMAN = ROOT / "library" / "manuel"

TYPES = {"photo", "micrographie", "schema", "graphique", "tableau", "objet",
         "decoration"}
TYPE_AR = {"photo": "صورة", "micrographie": "صورة مجهرية", "schema": "مخطط",
           "graphique": "منحنى بياناني", "tableau": "جدول", "objet": "جسم/أداة",
           "decoration": "زخرفة"}


def studio_root() -> Path:
    for p in Path(__file__).resolve().parents:
        if (p / "library" / "manuel").is_dir():
            return p
    raise SystemExit("[manuel] racine du studio introuvable (library/manuel/ manquant)")


ROOT = studio_root()
LIBMAN = ROOT / "library" / "manuel"


def load_chapters() -> list[dict]:
    out = []
    # v3.9: chapters live at manuel/<level>/<subject>/<chapter>/ (any depth)
    for p in sorted(LIBMAN.rglob("images.json")):
        data = json.loads(p.read_text(encoding="utf-8"))
        data["_dir"] = p.parent
        out.append(data)
    return out


def iter_images():
    for ch in load_chapters():
        for img in ch["images"]:
            yield {**img, "chapter": ch["chapter"], "_dir": ch["_dir"]}


# ------------------------------------------------------------------ commandes

def cmd_list(args) -> int:
    rows = []
    for img in iter_images():
        if args.theme and not img["chapter"].startswith(args.theme + "-") \
                and img["chapter"] != args.theme:
            continue
        if args.chapter and img["chapter"] != args.chapter:
            continue
        if args.type and img["type"] != args.type:
            continue
        if args.page and img["page"] != args.page:
            continue
        if args.q:
            needle = args.q.lower()
            hay = (img["desc"]["fr"] + " " + img["desc"]["ar"] + " " +
                   img["id"]).lower()
            if needle not in hay:
                continue
        rows.append(img)
    if not rows:
        print("[manuel] aucune image ne correspond aux filtres.")
        return 0
    print(f"{'ID':28} {'P.':>4} {'TYPE':13} DESCRIPTION (FR)")
    print("-" * 105)
    for img in rows[:args.limit]:
        print(f"{img['id']:28} {img['page']:>4} {img['type']:13} "
              f"{img['desc']['fr'][:62]}")
        print(f"{'':28} {'':4} {TYPE_AR.get(img['type'], ''):13} "
              f"{img['desc']['ar'][:62]}")
    print(f"\n{len(rows)} image(s)"
          + (f" — affichage limité à {args.limit}" if len(rows) > args.limit else ""))
    return 0


def cmd_info(args) -> int:
    for img in iter_images():
        if img["id"] == args.id or img["id"].startswith(args.id):
            print(f"=== {img['id']} — {img['desc']['fr']} ===")
            print(f"  ar        : {img['desc']['ar']}")
            print(f"  chapitre  : {img['chapter']}")
            print(f"  page(s)   : {', '.join(str(p) for p in img['pages'])}"
                  f" (principale : p.{img['page']})")
            print(f"  type      : {img['type']} ({TYPE_AR.get(img['type'], '')})")
            print(f"  fichier   : {img['_dir'].relative_to(ROOT) / img['file']}"
                  f"  [{img['size'][0]}×{img['size'][1]} px]")
            print(f"  plaque    : blender --background --python "
                  f"{img['_dir'].relative_to(ROOT) / 'build.py'} -- "
                  f"--image {img['id']} --preview --engine cycles")
            return 0
    print(f"[manuel] image introuvable : {args.id}")
    return 1


def cmd_stats(args) -> int:
    imgs = list(iter_images())
    by_type, by_theme = {}, {}
    for img in imgs:
        by_type[img["type"]] = by_type.get(img["type"], 0) + 1
        theme = img["chapter"].split("-")[0]
        by_theme[theme] = by_theme.get(theme, 0) + 1
    print(f"Images totales   : {len(imgs)}")
    print(f"Par type         : " + ", ".join(f"{k}={v}" for k, v in
                                             sorted(by_type.items(),
                                                    key=lambda kv: -kv[1])))
    print(f"Par axe          : " + ", ".join(f"{k}={v}" for k, v in
                                             sorted(by_theme.items())))
    print(f"Chapitres couverts : {len(load_chapters())}/15")
    return 0


PLATE_BUILD = '''# -*- coding: utf-8 -*-
"""Plaque document EDUAI générée pour {img_id} — p.{page} du manuel.

    blender --background --python build.py -- --preview --engine cycles
"""
import os
import sys
from pathlib import Path

import bpy


def studio_root():
    for p in Path(__file__).resolve().parents:
        if (p / "engines" / "blender" / "library" / "plates.py").exists():
            return p
    raise SystemExit("[eduai] racine du studio introuvable")


ROOT = studio_root()
sys.path.insert(0, str(ROOT / "engines" / "blender"))

from eduai_materials import render_still  # noqa: E402
from library.plates import build_reference_plate, setup_plate_scene  # noqa: E402

HERE = Path(__file__).resolve().parent

objects = build_reference_plate(
    image_path=str(HERE / "{img_file}"),
    caption={caption!r},
    page={page},
)
setup_plate_scene(objects)
bpy.ops.wm.save_as_mainfile(filepath=str(HERE / "{img_id}.blend"))
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
if "--preview" in argv:
    engine = "cycles" if "--engine cycles" in " ".join(argv) else \\
        os.environ.get("EDUAI_ENGINE", "eevee")
    render_still(HERE / "{img_id}-preview.png", engine=engine)
'''


def cmd_plate(args) -> int:
    for img in iter_images():
        if img["id"] == args.id or img["id"].startswith(args.id):
            dest = ROOT / args.to / img["id"]
            dest.mkdir(parents=True, exist_ok=True)
            shutil.copy2(img["_dir"] / img["file"], dest / Path(img["file"]).name)
            (dest / "build.py").write_text(
                PLATE_BUILD.format(img_id=img["id"],
                                   img_file=Path(img["file"]).name,
                                   caption=img["desc"]["fr"],
                                   page=img["page"]),
                encoding="utf-8")
            rel = dest.relative_to(ROOT)
            print(f"[manuel] plaque prête : {img['id']} → {rel}")
            print(f"  rendu : blender --background --python {rel / 'build.py'} "
                  f"-- --preview --engine cycles")
            return 0
    print(f"[manuel] image introuvable : {args.id}")
    return 1


def main() -> int:
    ap = argparse.ArgumentParser(description="Banque d'images du manuel (U9)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list", help="lister les images (filtres)")
    p_list.add_argument("--theme", help="t1..t5")
    p_list.add_argument("--chapter", help="id chapitre ex: t1-c1-...")
    p_list.add_argument("--type", choices=sorted(TYPES))
    p_list.add_argument("--page", type=int)
    p_list.add_argument("--q", help="recherche dans descriptions fr+ar")
    p_list.add_argument("--limit", type=int, default=40)
    p_list.set_defaults(func=cmd_list)

    p_info = sub.add_parser("info", help="détail d'une image")
    p_info.add_argument("id", help="identifiant ou préfixe ex: p034-0092")
    p_info.set_defaults(func=cmd_info)

    p_stats = sub.add_parser("stats", help="comptages")
    p_stats.set_defaults(func=cmd_stats)

    p_plate = sub.add_parser("plate", help="générer un dossier plaque prêt au rendu")
    p_plate.add_argument("id")
    p_plate.add_argument("--to", required=True, help="ex: output/<slug>/assets")
    p_plate.set_defaults(func=cmd_plate)

    args = ap.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
