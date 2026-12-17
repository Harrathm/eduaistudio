#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EDUAI Motion Studio v3.0.1 — assets de marque (charte graphique 2026).

Le studio n'a plus AUCUN logo reconstruit par script : tous les fichiers de
`assets/brand/` proviennent des PNG officiels uploadés par la chaîne
EDUAI Learning (navy + orange — Édition 2026). Ce script ne « dessine » rien :
il nettoie, rogne et décline les fichiers officiels.

    python scripts/eduai_brand_assets.py key <source.png> --slot full
    python scripts/eduai_brand_assets.py key <source.png> --slot white
    python scripts/eduai_brand_assets.py key <source.png> --slot mark
    python scripts/eduai_brand_assets.py variants

`key`   : nettoie un PNG officiel (détourage chroma si fond vert, défrange,
          neutralisation du RGB sous l'alpha, rognage sur le contenu, marge,
          largeur ≤1600) et l'installe dans l'emplacement demandé :
            --slot full  → assets/brand/logo-full.png   (logo officiel navy)
            --slot white → assets/brand/logo-white.png  (variante blanche)
            --slot mark  → assets/brand/logo-mark.png   (icône carrée)
`variants` : dérive les variantes techniques SANS redessiner :
            logo-black.png     = copie de logo-full.png (fonds clairs)
            logo-watermark.png = logo-white.png redimensionnée (h. 160 px)

Pipeline officiel (v3.0.1) :
    python scripts/eduai_brand_assets.py key eduai_logo_t.png --slot full
    python scripts/eduai_brand_assets.py key eduai_logo_white_transparent2.png --slot white
    python scripts/eduai_brand_assets.py key eduai_icon_transparent.png --slot mark
    python scripts/eduai_brand_assets.py variants

Le logo officiel reste la propriété de la chaîne EDUAI Learning — usage
interne au studio uniquement. Palette officielle : config/eduai.theme.json.
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
BRAND_DIR = ROOT / "assets" / "brand"

SLOTS = {
    "full": "logo-full.png",
    "white": "logo-white.png",
    "mark": "logo-mark.png",
}

INK_DARK = (13, 27, 42, 255)  # #0D1B2A — Navy 100 % (charte 2026)


def log(msg: str) -> None:
    print(f"brand ▸ {msg}")


def _despill(im: Image.Image) -> int:
    """Supprime toute dominante verte (g > max(r,b)) sur les pixels visibles.
    Retourne le nombre de pixels corrigés."""
    px = im.load()
    fixed = 0
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            if g > max(r, b):
                excess = g - max(r, b)
                if a < 255 and excess > 40 and g > 120:
                    px[x, y] = (r, g, b, 0)          # reste de chroma sur la bordure
                else:
                    px[x, y] = (r, max(r, b), b, a)  # despill simple
                fixed += 1
    return fixed


# ------------------------------------------------------------------ key
def cmd_key(source: str, slot: str = "full", max_width: int = 1600,
            pad: int = 12) -> Path:
    if slot not in SLOTS:
        log(f"emplacement inconnu « {slot} » — choix : {', '.join(SLOTS)}")
        sys.exit(1)
    src = Path(source)
    if not src.exists():
        log(f"source introuvable : {src}")
        sys.exit(1)
    im = Image.open(src).convert("RGBA")
    w, h = im.size
    px = im.load()

    # 1) chroma-key si le fond vert n'est pas déjà transparent (JPG/exports)
    alpha0 = im.getchannel("A")
    opaque_bg = sum(alpha0.histogram()[240:]) / (w * h)
    if opaque_bg > 0.85:  # alpha quasi opaque partout → fond vert à retirer
        log("alpha opaque détecté — détourage chroma du fond vert")
        for y in range(h):
            for x in range(w):
                r, g, b, a = px[x, y]
                excess = g - max(r, b)
                if excess > 60 and g > 90:          # franc vert → transparent
                    px[x, y] = (r, g, b, 0)
                elif excess > 18:                    # bordure → alpha proportionnel
                    px[x, y] = (r, min(g, max(r, b) + 8), b,
                                int(a * max(0.0, 1 - (excess - 18) / 42)))

    # 2) neutraliser le RGB sous les pixels transparents : sinon le
    # rééchantillonnage LANCZOS « saigne » la couleur du fond dans les bords
    neutral = INK_DARK[:3]
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a == 0:
                px[x, y] = (*neutral, 0)

    # 3) anti-frange : aucune dominante verte ne doit subsister
    fringe = _despill(im)
    log(f"pixels désaturés/supprimés (frange) : {fringe}")

    # 4) rognage sur le contenu + marge
    bbox = im.getchannel("A").getbbox()
    if bbox:
        x0, y0, x1, y1 = bbox
        box = (max(0, x0 - pad), max(0, y0 - pad),
               min(w, x1 + pad), min(h, y1 + pad))
        im = im.crop(box)
    if im.width > max_width:
        ratio = max_width / im.width
        im = im.resize((max_width, round(im.height * ratio)), Image.LANCZOS)
        _despill(im)  # 5) le rééchantillonnage peut réintroduire une frange

    BRAND_DIR.mkdir(parents=True, exist_ok=True)
    out = BRAND_DIR / SLOTS[slot]
    im.save(out, optimize=True)
    log(f"{SLOTS[slot]} : {im.size[0]}x{im.size[1]} (depuis {src.name})")
    return out


# ------------------------------------------------------------------ variants
def cmd_variants(watermark_height: int = 160) -> None:
    """Variantes techniques — toujours dérivées des PNG officiels, jamais
    redessinées : le rendu de la marque reste celui du fichier source."""
    full = BRAND_DIR / "logo-full.png"
    white = BRAND_DIR / "logo-white.png"
    if not full.exists():
        log("logo-full.png manquant — lance d'abord : key <source.png> --slot full")
        sys.exit(1)
    if not white.exists():
        log("logo-white.png manquant — lance d'abord : key <source.png> --slot white")
        sys.exit(1)

    # logo-black.png — le logo officiel navy se pose tel quel sur fond clair
    shutil.copy2(full, BRAND_DIR / "logo-black.png")
    log(f"logo-black.png : copie officielle de {full.name}")

    # logo-watermark.png — variante blanche officielle, hauteur 160 px
    base = Image.open(white).convert("RGBA")
    ratio = watermark_height / base.height
    wm = base.resize((round(base.width * ratio), watermark_height),
                     Image.LANCZOS)
    wm.save(BRAND_DIR / "logo-watermark.png", optimize=True)
    log(f"logo-watermark.png : {wm.size[0]}x{wm.size[1]} (depuis logo-white.png)")


def main() -> None:
    ap = argparse.ArgumentParser(description="EDUAI — assets de marque (PNG officiels)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    k = sub.add_parser("key", help="nettoyer un PNG officiel et l'installer")
    k.add_argument("source")
    k.add_argument("--slot", choices=sorted(SLOTS), default="full",
                   help="emplacement cible (full / white / mark)")
    k.add_argument("--max-width", type=int, default=1600)
    v = sub.add_parser("variants", help="dériver noir + filigrane (sans redessiner)")
    v.add_argument("--watermark-height", type=int, default=160)
    args = ap.parse_args()
    if args.cmd == "key":
        cmd_key(args.source, args.slot, args.max_width)
    else:
        cmd_variants(args.watermark_height)


if __name__ == "__main__":
    main()
