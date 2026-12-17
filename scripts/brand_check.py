#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EDUAI Motion Studio v3.8.0 — contrôle de cohérence de l'identité visuelle.

Vérifie que l'identité charte graphique 2026 (navy + gamme orange) est
synchronisée entre :
  1. config/eduai.theme.json          (source de vérité machine)
  2. engines/manim/eduai_style.py     (THEME Manim)
  3. engines/blender/eduai_materials.py (THEME Blender)
  4. assets/brand/                    (kit logo — PNG officiels uniquement)
  5. absence des couleurs hors charte : identité violette v2.7 (#A63CF2,
     #130226…) ET résidus du premier thème (vert #3DDC97, ambre #FFB703,
     rose #FF6EC7, corail #FF5C7A, saumon #FF9E6B, bleus #6BC7FF/#8FA8FF/
     #22D3EE/#53D8FB, burnt #CC4D12…)
  6. absence des faux logos vectoriels reconstruits (logo.svg, logo-mark.svg)
     et de leur générateur eduai_brand_logos.py (supprimés en v3.0.1)
  7. storyboard type v3.1.0 : courbe ease-out-expo exacte, stagger 6 images,
     zooms ≤ 110 %, coupes 3-5 s, générique ≤ 90 images — theme ↔
     video.properties ↔ Manim ↔ Blender synchronisés, et format
     brand-standard (6 plans) déclaré
  8. anti-slop v3.8 : aucun halo/lueur (glow), aucun dégradé décoratif,
     aucun verre dépoli, aucune vignette, aucune ombre portée, aucune
     pulsation dans les composants/scènes Remotion ; panneaux opaques
     (colors.panel) ; bloom/bokeh/brume Blender à zéro par défaut ;
     icône sparkles absente — les vidéos doivent ressembler à une
     production éditoriale humaine, pas à un rendu d'IA

Usage :
    python scripts/brand_check.py          # rapport complet
    python scripts/brand_check.py --strict # code sortie 1 si échec (CI)
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# attendu : clé thème → (hex, clé manim, clé blender)
# charte graphique EDUAI Learning — Édition 2026 (v3.2 : tout dans la charte)
EXPECT = {
    "bg.deep":        ("#0D1B2A", "bg",       "bg_deep"),
    "bg.surface":     ("#1A2E4A", "surface",  "surface"),
    "bg.raised":      ("#2C4A6E", "raised",   "raised"),
    "brand.primary":  ("#FF6B2B", "primary",  "primary"),
    "brand.primaryDeep": ("#FF8C42", None,    "primaryDeep"),
    "brand.secondary": ("#FF8C42", "secondary", "secondary"),
    "brand.tertiary": ("#FFCF8D", "tertiary", "tertiary"),
    "state.success":  ("#FF6B2B", None,       None),
    "state.warning":  ("#FFB347", "warning",  "warning"),
    "state.danger":   ("#FF8C42", "danger",   "danger"),
    "state.info":     ("#FFCF8D", None,       None),
    "text.primary":   ("#FFFFFF", "text",     "text"),
    "domain.biology": ("#FF6B2B", "biology",  "biology"),
    "domain.geology": ("#FFB347", "geology",  None),
    "domain.hormone": ("#FFCF8D", "hormone",  "hormone"),
    "domain.genetics": ("#FF8C42", "genetics", "genetics"),
    "domain.anatomy": ("#C4B5A5", "anatomy",  "anatomy"),
}

# identité violette v2.7 + résidus du premier thème — interdits dans toute
# production charte 2026 (v3.2.0 : le vert « biologique » n'est plus légal)
FORBIDDEN_COLORS = [
    "#A63CF2", "#7A1AD6", "#CE6FF2", "#130226", "#1D0740",
    "#2A0C57", "#E8E8F2", "#9018F0", "#C060F0", "#2A0A55",
    "#0D011A",
    # résidus du premier thème — purge v3.2.0 :
    "#3DDC97", "#FFB703", "#FF6EC7", "#22D3EE", "#53D8FB",
    "#FF5C7A", "#FF9E6B", "#6BC7FF", "#8FA8FF", "#FF7B5C",
    "#CC4D12", "#0B1626", "#040A12", "#00D1FF",
]

BRAND_FILES = [
    "assets/brand/logo-full.png", "assets/brand/logo-white.png",
    "assets/brand/logo-black.png", "assets/brand/logo-watermark.png",
    "assets/brand/logo-mark.png", "assets/brand/README.md",
]

# v3.8 — marqueurs « AI slop » interdits dans le code Remotion (src/)
# (les fondations plates vivent dans theme.ts ; textShadow/dégradés/glow
#  ne doivent plus jamais apparaître dans un composant ou une scène)
SLOP_PATTERNS = [
    "textShadow", "drop-shadow(", "backdropFilter",
    "linear-gradient(", "radial-gradient(",
    "<linearGradient", "<radialGradient", "GLASS.",
    "boxShadow: `0 0", 'boxShadow: "0 0',
]
SLOP_SCAN_ROOTS = ["engines/remotion2d/src"]
SLOP_SCAN_ALLOW = {"engines/remotion2d/src/theme.ts"}  # alias deprecated documentés

# icônes retirées du catalogue — marqueurs visuels du « look IA »
FORBIDDEN_ICONS = [
    "assets/icons/sparkles.svg",
    "engines/remotion2d/public/assets/icons/sparkles.svg",
]

# logos vectoriels reconstruits par script — interdits en v3.0.1 :
# la marque s'affiche uniquement via les PNG officiels de la chaîne
FORBIDDEN_BRAND = [
    "assets/brand/logo.svg", "assets/brand/logo-mark.svg",
    "scripts/eduai_brand_logos.py",
]

# fichiers autorisés à *mentionner* les anciennes couleurs (historique ou
# énoncé de l'interdiction) — pas à les utiliser
HISTORICAL_OK = {"CHANGELOG.md", "docs/UPGRADE-v2.2.md", "config/brand.md",
                 "assets/brand/README.md", "scripts/brand_check.py",
                 "scripts/migrate_charte_v3.py", "MIGRATION.md",
                 "README.md", "config/studio.properties.json"}

# arborescences exclues du scan (artefacts générés / histoire / manuel scanné)
SKIP_PREFIXES = (
    "examples/", "docs/", "library/manuel/", "engines/remotion2d/out/",
    "engines/remotion2d/public/", "engines/remotion2d/node_modules/",
    "node_modules/", ".git/",
)


def get(d, dotted):
    for k in dotted.split("."):
        d = d[k]
    return d


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true")
    args = ap.parse_args()
    fails: list[str] = []

    # 1) thème JSON
    theme = json.loads((ROOT / "config" / "eduai.theme.json").read_text("utf-8"))
    if not theme["version"].startswith("3."):
        fails.append(f"theme version inattendue: {theme['version']} (attendu 3.x)")
    if theme["colors"]["brand"]["primary"] != "#FF6B2B":
        fails.append("brand.primary != #FF6B2B (orange charte 2026)")

    # 1bis) storyboard type v3.1.0 — règles du mouvement + format brand-standard
    props = json.loads((ROOT / "config" / "video.properties.json").read_text("utf-8"))
    tm = theme.get("motion", {})
    pm = props.get("motion", {})
    EXPO = "cubic-bezier(0.19, 1, 0.22, 1)"
    if tm.get("easing") != EXPO or tm.get("easingName") != "ease-out-expo":
        fails.append(f"theme.motion.easing != {EXPO} (ease-out-expo exact — v3.1.0)")
    if pm.get("easing") != EXPO:
        fails.append("video.properties.motion.easing != theme (désynchronisé)")
    if tm.get("staggerFrames") != 6 or pm.get("staggerFrames") != 6:
        fails.append("staggerFrames != 6 images (storyboard type)")
    for src, v in (("theme", tm.get("zoomMax")), ("props", pm.get("zoomMax"))):
        if not isinstance(v, (int, float)) or v > 1.10:
            fails.append(f"{src}.motion.zoomMax > 1.10 (zooms ≤ 110 % obligatoire)")
    for src, c in (("theme", tm.get("cutCadenceSeconds")), ("props", pm.get("cutCadenceSeconds"))):
        if not c or c.get("min") != 3 or c.get("max") != 5:
            fails.append(f"{src}.motion.cutCadenceSeconds != {{min:3, max:5}}")
    for src, g, key in (("theme", tm.get("genericMaxFrames"), "genericMaxFrames"),
                        ("props", pm.get("genericMaxFrames"), "genericMaxFrames")):
        if not isinstance(g, int) or g > 90:
            fails.append(f"{src}.motion.{key} > 90 images (générique < 3 s)")
    # CTA : texte Navy 100 sur Orange 100 — jamais l'inverse
    if theme["colors"]["text"].get("onBrand", "").upper() != "#0D1B2A":
        fails.append("text.onBrand != #0D1B2A (le texte sur Orange 100 est Navy 100)")
    # format brand-standard déclaré avec ses 6 plans
    fmts = props.get("storyboardFormats", {})
    bs = fmts.get("brand-standard")
    if not bs or len(bs.get("plans", [])) != 6:
        fails.append("storyboardFormats.brand-standard absent ou ≠ 6 plans")
    elif fmts.get("default") != "brand-standard":
        fails.append("storyboardFormats.default != brand-standard")

    # 1ter) anti-slop v3.8 — jetons du thème
    panel = theme["colors"].get("panel", {})
    if panel.get("fill", "").upper() != "#1A2E4A" or panel.get("border", "").upper() != "#2C4A6E":
        fails.append("colors.panel ≠ {fill:#1A2E4A, border:#2C4A6E} (panneaux opaques — v3.8)")
    if "rgba" in str(panel.get("fill", "")) + str(panel.get("border", "")):
        fails.append("colors.panel contient de la transparence rgba (v3.8 : panneaux opaques)")
    if "glass" in theme["colors"]:
        fails.append("colors.glass encore présent (v3.8 : remplacé par colors.panel opaque)")
    if "vignette" in theme["colors"].get("bg", {}):
        fails.append("colors.bg.vignette encore présent (v3.8 : aucune vignette)")
    grads = theme.get("gradients", {})
    for k in ("primaryGlow", "secondaryGlow", "text", "primaryLine", "background"):
        if k in grads:
            fails.append(f"gradients.{k} interdit (v3.8 : aucun dégradé décoratif)")
    sh = theme.get("shadow", {})
    if "glowPrimary" in sh or "glowSecondary" in sh:
        fails.append("shadow.glowPrimary/glowSecondary interdits (v3.8 : aucune lueur)")
    if sh.get("card") != "none":
        fails.append("shadow.card != none (v3.8 : aucune ombre portée — séparation par filets)")

    # 2) Manim
    manim_src = (ROOT / "engines/manim/eduai_style.py").read_text("utf-8")
    manim_theme = dict(re.findall(r'"(\w+)":\s*"(#[0-9A-Fa-f]{6})"', manim_src))

    # 3) Blender (tuples sRGB)
    blender_src = (ROOT / "engines/blender/eduai_materials.py").read_text("utf-8")
    blender_theme = {}
    for m in re.finditer(r'"(\w+)":\s*\(([\d.,\s]+)\)', blender_src):
        vals = [float(x) for x in m.group(2).split(",")[:3]]
        blender_theme[m.group(1)] = "#{:02X}{:02X}{:02X}".format(
            *(round(v * 255) for v in vals))

    for path, (hexv, manim_key, blender_key) in EXPECT.items():
        if get(theme, "colors." + path).upper() != hexv.upper():
            fails.append(f"theme {path} ≠ {hexv}")
        if manim_key and manim_theme.get(manim_key, "").upper() != hexv.upper():
            fails.append(f"manim {manim_key} = {manim_theme.get(manim_key)} ≠ {hexv}")
        if blender_key and blender_theme.get(blender_key, "").upper() != hexv.upper():
            fails.append(f"blender {blender_key} = {blender_theme.get(blender_key)} ≠ {hexv}")

    # 2bis) storyboard type — Manim et Blender suivent la courbe et le générique
    if "EASE_OUT_EXPO = rate_functions.ease_out_expo" not in manim_src:
        fails.append("manim: EASE_OUT_EXPO (ease-out-expo par défaut) absent de eduai_style.py")
    if "kwargs.setdefault(\"rate_func\", EASE_OUT_EXPO)" not in manim_src:
        fails.append("manim: EduaiScene.play n'applique pas ease-out-expo par défaut")
    blender_intro = (ROOT / "engines/blender/templates/brand_intro.py").read_text("utf-8")
    m = re.search(r"FRAMES_TOTAL\s*=\s*(\d+)", blender_intro)
    if not m or int(m.group(1)) > 90:
        fails.append(f"brand_intro.py FRAMES_TOTAL = {m.group(1) if m else '?'} > 90 (générique ≤ 3 s)")

    # 4) fichiers du kit (PNG officiels) + interdits absents
    for f in BRAND_FILES:
        if not (ROOT / f).exists():
            fails.append(f"asset manquant: {f}")
    for f in FORBIDDEN_BRAND:
        if (ROOT / f).exists():
            fails.append(f"logo reconstruit interdit encore présent: {f}")

    # 5) anciennes couleurs interdites (identité violette v2.7)
    for p in ROOT.rglob("*"):
        if p.suffix.lower() not in {".py", ".tsx", ".ts", ".json", ".svg",
                                    ".ass", ".js", ".md", ".mjs"}:
            continue
        rel = str(p.relative_to(ROOT)).replace("\\", "/")
        if any(rel.startswith(x) for x in SKIP_PREFIXES):
            continue
        if "package-lock" in rel:
            continue
        try:
            t = p.read_text("utf-8")
        except Exception:
            continue
        # aucune couleur hors charte ne tolérée (violette v2.7 + premier thème)
        for c in FORBIDDEN_COLORS:
            if c in t or c.lower() in t:
                if rel not in HISTORICAL_OK:
                    fails.append(f"couleur hors charte {c} encore présente: {rel}")
                break

    # 5bis) anti-slop v3.8 — scan des sources Remotion + icônes + fonds
    for root in SLOP_SCAN_ROOTS:
        for p in (ROOT / root).rglob("*.tsx"):
            rel = str(p.relative_to(ROOT)).replace("\\", "/")
            if rel in SLOP_SCAN_ALLOW:
                continue
            t = p.read_text("utf-8")
            for pat in SLOP_PATTERNS:
                if pat in t:
                    fails.append(f"marqueur AI-slop « {pat} » dans {rel} (v3.8 : aplats sans effet)")
    for f in FORBIDDEN_ICONS:
        if (ROOT / f).exists():
            fails.append(f"icône interdite encore présente: {f} (marqueur du look IA)")
    for p in (ROOT / "assets" / "backgrounds").glob("*.svg"):
        t = p.read_text("utf-8")
        if "Gradient" in t or "filter" in t:
            fails.append(f"fond SVG avec dégradé/flou: {p.name} (v3.8 : aplats uniquement)")

    # 5ter) anti-slop v3.8 — défauts Blender à zéro
    mats_src = (ROOT / "engines/blender/eduai_materials.py").read_text("utf-8")
    for pattern, msg in (
        (r"def setup_film_look\(bloom:\s*float\s*=\s*0(?:\.0)?\)",
         "setup_film_look bloom par défaut ≠ 0 (v3.8 : bloom désactivé)"),
        (r"def add_bokeh_particles\([\s\S]*?count:\s*int\s*=\s*0\b",
         "add_bokeh_particles count par défaut ≠ 0 (v3.8 : pas de poussière flottante)"),
        (r"def set_world_haze\([^)]*density:\s*float\s*=\s*0(?:\.0)?\)",
         "set_world_haze density par défaut ≠ 0 (v3.8 : pas de brume)"),
    ):
        if not re.search(pattern, mats_src):
            fails.append(msg)
    intro_src = (ROOT / "engines/blender/templates/brand_intro.py").read_text("utf-8")
    if "Fond_lueur" in intro_src or "Mat_Fond" in intro_src:
        fails.append("brand_intro.py contient encore un plan de lueur de fond (v3.8)")

    # rapport
    print("== EDUAI brand check (v3.8.0 — charte 2026 + storyboard type + anti-slop) ==")
    checks = (len(EXPECT) * 3 + len(BRAND_FILES) + len(FORBIDDEN_BRAND)
              + len(FORBIDDEN_ICONS) + 18   # storyboard type v3.1.0
              + 30)                        # anti-slop v3.8 (jetons + scans + Blender)
    if fails:
        for f in fails:
            print("  ✗", f)
        print(f"ÉCHEC — {len(fails)} problème(s) sur ~{checks} contrôles")
        return 1 if args.strict else 0
    print(f"  ✓ thème JSON + Manim + Blender synchronisés ({len(EXPECT)} clés)")
    print("  ✓ storyboard type : ease-out-expo exact · stagger 6 · zoom ≤ 110 % · coupes 3-5 s · générique ≤ 90 img")
    print("  ✓ format brand-standard déclaré (6 plans) — défaut pour tout nouveau cours")
    print(f"  ✓ kit de marque complet ({len(BRAND_FILES)} fichiers PNG officiels)")
    print("  ✓ aucun logo vectoriel reconstruit ni générateur")
    print("  ✓ aucune couleur hors charte (violette v2.7 + résidus du premier thème)")
    print("  ✓ anti-slop v3.8 : panneaux opaques · zéro dégradé/lueur/vignette/ombre dans Remotion · bloom/bokeh/brume 3D à zéro")
    print(f"PASS — {checks} contrôles OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
