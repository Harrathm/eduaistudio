#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EDUAI Motion Studio v2 — U7 Anatomical Asset Library CLI.

مخزن الأصول المُحقَّقة: list / info / validate / index / export / stats
بلا اعتماديات خارجية — Python 3.9+.

أمثلة:
    python scripts/library.py list
    python scripts/library.py list --type 3d-model --tag spermatogenese
    python scripts/library.py info svt-humain-testicule
    python scripts/library.py validate
    python scripts/library.py index
    python scripts/library.py export svt-humain-epididyme --to output/lecon-2/assets
    python scripts/library.py stats
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from datetime import date
from pathlib import Path

SEMVER = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$")
SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)+$")
TYPES = {"3d-model", "diagram", "motion-graphic", "chart", "reference-image"}
ENGINES = {"blender", "remotion", "manim"}
ASSET_STATUS = {"draft", "review", "validated"}
REVIEW_STATUS = {"pending", "changes-requested", "approved"}


def studio_root() -> Path:
    for p in Path(__file__).resolve().parents:
        if (p / "library").is_dir() and (p / "engines").is_dir():
            return p
    raise SystemExit("[library] root du studio introuvable (library/ + engines/ manquants)")


ROOT = studio_root()
LIB = ROOT / "library"


def iter_assets() -> list[Path]:
    return sorted(p for p in LIB.rglob("asset.json") if "schemas" not in p.parts)


def load_manifest(path: Path) -> dict:
    try:
        with path.open(encoding="utf-8") as fh:
            return json.load(fh)
    except json.JSONDecodeError as exc:
        raise SystemExit(f"[library] JSON invalide : {path.relative_to(ROOT)} — {exc}")


# ----------------------------------------------------------------- validation

def validate_manifest(m: dict, path: Path) -> list[str]:
    errs: list[str] = []
    rel = path.relative_to(ROOT)
    req = ["$schema", "id", "title", "domain", "chapter", "type", "engine",
           "version", "status", "tags", "sources", "review", "reuseFor"]
    for key in req:
        if key not in m:
            errs.append(f"{rel}: champ requis manquant « {key} »")
    if errs:
        return errs

    if not SLUG.match(m["id"]):
        errs.append(f"{rel}: id « {m['id']} » n'est pas un slug domain-theme-organe")
    for lang in ("fr", "ar"):
        if not m["title"].get(lang):
            errs.append(f"{rel}: title.{lang} vide")
    if m["type"] not in TYPES:
        errs.append(f"{rel}: type inconnu « {m['type']} »")
    if m["engine"] not in ENGINES:
        errs.append(f"{rel}: engine inconnu « {m['engine']} »")
    if not SEMVER.match(m["version"]):
        errs.append(f"{rel}: version non SemVer « {m['version']} »")
    if m["status"] not in ASSET_STATUS:
        errs.append(f"{rel}: status inconnu « {m['status']} »")
    if m.get("style", "hybrid") != "hybrid":
        errs.append(f"{rel}: style doit rester « hybrid » (identité v2)")
    if len(m["tags"]) < 2:
        errs.append(f"{rel}: tags < 2")

    # builder (blender) ou asset (remotion/manim)
    folder = path.parent
    if m["type"] in ("3d-model", "reference-image"):
        builder = m.get("builder")
        if not builder:
            errs.append(f"{rel}: type {m['type']} sans bloc builder")
        else:
            bfile = folder / builder.get("file", "")
            if not bfile.exists():
                errs.append(f"{rel}: builder.file introuvable : {builder.get('file')}")
            else:
                fn = builder.get("function", "")
                if not fn.startswith("build_") or fn not in bfile.read_text(encoding="utf-8"):
                    errs.append(f"{rel}: fonction « {fn} » absente de {builder.get('file')}")
            blib = ROOT / builder.get("library", "")
            if not blib.exists():
                errs.append(f"{rel}: builder.library introuvable : {builder.get('library')}")
        if m["type"] == "reference-image":
            # v2.8 — banque d'images du manuel : manifeste images.json obligatoire
            images_block = m.get("images")
            if not images_block:
                errs.append(f"{rel}: type reference-image sans bloc images")
            else:
                imf = folder / images_block.get("manifest", "")
                if not imf.exists():
                    errs.append(f"{rel}: images.manifest introuvable : "
                                f"{images_block.get('manifest')}")
                else:
                    imgs = json.loads(imf.read_text(encoding="utf-8"))
                    for i, img in enumerate(imgs.get("images", [])):
                        if not (folder / img.get("file", "")).exists():
                            errs.append(f"{rel}: images[{i}].file introuvable : "
                                        f"{img.get('file')}")
                            continue
                        if not img.get("desc", {}).get("fr") or not img["desc"].get("ar"):
                            errs.append(f"{rel}: images[{i}].desc fr/ar incomplet")
                        if not img.get("page") or not img.get("type"):
                            errs.append(f"{rel}: images[{i}].page/type manquant")
                    if images_block.get("count") != len(imgs.get("images", [])):
                        errs.append(f"{rel}: images.count ≠ nombre d'entrées du manifeste")
    else:
        asset_block = m.get("asset")
        if not asset_block:
            errs.append(f"{rel}: type {m['type']} sans bloc asset")
        elif not (folder / asset_block.get("file", "")).exists():
            errs.append(f"{rel}: asset.file introuvable : {asset_block.get('file')}")

    if not m["sources"]:
        errs.append(f"{rel}: sources vide — un actif sans source reste en draft")
    for i, src in enumerate(m["sources"]):
        if not str(src.get("url", "")).startswith("https://"):
            errs.append(f"{rel}: sources[{i}].url doit commencer par https://")
        if not src.get("title"):
            errs.append(f"{rel}: sources[{i}].title vide")

    review = m["review"]
    if review.get("status") not in REVIEW_STATUS:
        errs.append(f"{rel}: review.status inconnu « {review.get('status')} »")
    if m["status"] == "validated":
        for key in ("reviewer", "date", "checklist"):
            if not review.get(key):
                errs.append(f"{rel}: actif validated sans review.{key}")
    if m["status"] == "validated" and review.get("status") != "approved":
        errs.append(f"{rel}: status=validated exige review.status=approved")

    for i, item in enumerate(m["reuseFor"]):
        if not item.get("video") or not item.get("roles"):
            errs.append(f"{rel}: reuseFor[{i}] incomplet (video + roles)")
    return errs


def cmd_validate(args) -> int:
    paths = iter_assets()
    if not paths:
        print("[library] aucun asset.json trouvé sous library/")
        return 1
    total_errs, ok = [], 0
    for p in paths:
        errs = validate_manifest(load_manifest(p), p)
        if errs:
            total_errs.extend(errs)
        else:
            ok += 1
            print(f"  OK  {p.parent.relative_to(LIB)}  ({load_manifest(p)['id']})")
    if total_errs:
        print("\n[library] ÉCHEC de validation :")
        for e in total_errs:
            print(f"  ✗ {e}")
        print(f"\n{ok}/{len(paths)} valides — corrigez les erreurs ci-dessus.")
        return 1
    print(f"\n[library] {ok}/{len(paths)} manifestes validés ✓")
    return 0


# ----------------------------------------------------------------- index

def build_index() -> dict:
    assets = []
    for p in iter_assets():
        m = load_manifest(p)
        files = m.get("files", {})
        built = bool(files.get("model") and (p.parent / files["model"]).exists()) \
            or bool(m.get("asset") and (p.parent / m["asset"]["file"]).exists()) \
            or bool(files.get("manifest") and (p.parent / files["manifest"]).exists())
        preview = bool(files.get("preview") and (p.parent / files["preview"]).exists())
        assets.append({
            "id": m["id"],
            "title": m["title"],
            "chapter": m["chapter"],
            "domain": m.get("domain", ""),
            "level": m.get("level", []),
            "type": m["type"],
            "engine": m["engine"],
            "version": m["version"],
            "status": m["status"],
            "tags": m["tags"],
            "reuseFor": [r["video"] for r in m["reuseFor"]],
            "built": built,
            "preview": preview,
            "path": str(p.parent.relative_to(ROOT)).replace("\\", "/"),
        })
    return {
        "$comment": "INDEX généré par scripts/library.py index — ne pas éditer à la main.",
        "generated": date.today().isoformat(),
        "root": "library/",
        "total": len(assets),
        "byType": _counts(assets, "type"),
        "byStatus": _counts(assets, "status"),
        "byEngine": _counts(assets, "engine"),
        "assets": assets,
    }


def _counts(assets: list[dict], key: str) -> dict:
    out: dict[str, int] = {}
    for a in assets:
        out[a[key]] = out.get(a[key], 0) + 1
    return dict(sorted(out.items()))


def cmd_index(args) -> int:
    index = build_index()
    out = LIB / "INDEX.json"
    out.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"[library] INDEX.json régénéré : {index['total']} actifs "
          f"(types: {_fmt_counts(index['byType'])} · statuts: {_fmt_counts(index['byStatus'])})")
    return 0


def _fmt_counts(counts: dict) -> str:
    return ", ".join(f"{k}={v}" for k, v in counts.items()) or "—"


# ----------------------------------------------------------------- list/info

def _filter_assets(args) -> list[dict]:
    index = build_index()
    rows = index["assets"]
    if args.type:
        rows = [r for r in rows if r["type"] == args.type]
    if args.engine:
        rows = [r for r in rows if r["engine"] == args.engine]
    if args.status:
        rows = [r for r in rows if r["status"] == args.status]
    if args.tag:
        rows = [r for r in rows if args.tag in r["tags"]]
    if getattr(args, "level", None):  # v3.9 --level (manuel par niveau)
        rows = [r for r in rows if args.level in r.get("level", [])]
    if getattr(args, "domain", None):  # v3.9 --domain (svt, manuel, ...)
        rows = [r for r in rows if r.get("domain") == args.domain]
    return rows


def cmd_list(args) -> int:
    rows = _filter_assets(args)
    if not rows:
        print("[library] aucun actif ne correspond aux filtres.")
        return 0
    print(f"{'ID':32} {'TYPE':14} {'MOTEUR':9} {'VER':7} {'STATUT':10} {'BÂTI':5} TITRE")
    print("-" * 100)
    for r in rows:
        print(f"{r['id']:32} {r['type']:14} {r['engine']:9} {r['version']:7} "
              f"{r['status']:10} {'oui' if r['built'] else 'non':5} {r['title']['fr']}")
        print(f"{'':32} réutilisable pour : {', '.join(r['reuseFor'])}")
    print(f"\n{len(rows)} actif(s) — détail : python scripts/library.py info <id>")
    return 0


def _find_asset(asset_id: str) -> Path:
    for p in iter_assets():
        if load_manifest(p).get("id") == asset_id:
            return p
    raise SystemExit(f"[library] actif introuvable : {asset_id} (voir: list)")


def cmd_info(args) -> int:
    p = _find_asset(args.id)
    m = load_manifest(p)
    print(f"=== {m['id']} — {m['title']['fr']} / {m['title']['ar']} ===")
    print(json.dumps(m, ensure_ascii=False, indent=2))
    folder = p.parent
    if m["type"] == "3d-model":
        print("\nConstruire :")
        print(f"  cd {folder.relative_to(ROOT)}")
        print(f"  {m['builder']['buildCommand']}")
        print("  (sans GPU / en RDP : ajoutez --engine cycles)")
    else:
        print("\nConsommer : copier le fichier dans public/ ou importer via staticFile()")
    print("Exporter   : python scripts/library.py export", m["id"], "--to output/<slug>/assets")
    return 0


# ----------------------------------------------------------------- export

def cmd_export(args) -> int:
    p = _find_asset(args.id)                # p = chemin du FICHIER asset.json
    m = load_manifest(p)
    src = p.parent                          # le dossier de l'actif, pas le manifeste
    dest = ROOT / args.to / src.name
    if dest.exists() and not args.force:
        raise SystemExit(f"[library] destination existante : {dest} (utilisez --force)")
    shutil.copytree(src, dest, dirs_exist_ok=bool(args.force))
    rel = dest.relative_to(ROOT)
    n = sum(1 for f in dest.rglob("*") if f.is_file())
    print(f"[library] exporté : {m['id']} → {rel} ({n} fichiers)")
    if m["type"] == "3d-model":
        print(f"  build : blender --background --python {rel / m['builder']['file']} -- --preview")
    print("  Le manifeste reste la source de vérité — citez l'id du modèle dans scene.json.")
    return 0


# ----------------------------------------------------------------- stats

def cmd_stats(args) -> int:
    index = build_index()
    reuse = set()
    for a in index["assets"]:
        reuse.update(a["reuseFor"])
    print(f"Actifs          : {index['total']}")
    print(f"Par type        : {_fmt_counts(index['byType'])}")
    print(f"Par statut      : {_fmt_counts(index['byStatus'])}")
    print(f"Par moteur      : {_fmt_counts(index['byEngine'])}")
    print(f"Vidéos couvertes (reuseFor) : {len(reuse)}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="U7 Asset Library CLI")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list", help="lister les actifs (avec filtres)")
    for key in ("type", "engine", "status", "tag", "level", "domain"):
        p_list.add_argument(f"--{key}", help=f"filtre par {key}")
    p_list.set_defaults(func=cmd_list)

    p_info = sub.add_parser("info", help="détail complet d'un actif")
    p_info.add_argument("id")
    p_info.set_defaults(func=cmd_info)

    p_val = sub.add_parser("validate", help="valider tous les manifestes")
    p_val.set_defaults(func=cmd_validate)

    p_idx = sub.add_parser("index", help="régénérer library/INDEX.json")
    p_idx.set_defaults(func=cmd_index)

    p_exp = sub.add_parser("export", help="copier un actif vers un dossier de leçon")
    p_exp.add_argument("id")
    p_exp.add_argument("--to", required=True, help="ex: output/<slug>/assets")
    p_exp.add_argument("--force", action="store_true")
    p_exp.set_defaults(func=cmd_export)

    p_stat = sub.add_parser("stats", help="comptages résumés")
    p_stat.set_defaults(func=cmd_stats)

    args = ap.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
