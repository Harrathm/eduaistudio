#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Migration unique v3.0 — charte graphique 2026.

Recolore les schémas SVG de la bibliothèque (`library/svt/**/*.svg`) de
l'identité violette v2.7 vers l'identité charte 2026 (navy + orange + crème),
sur le même principe que la migration v2.7 (cf. anciennes couleurs cyan).
Les couleurs scientifiques (vert/ambre/corail/rose/cyan…) restent inchangées.

Idempotent : ré-exécuter ne change rien (les couleurs sources disparaissent).

Usage (à la racine du studio) :
    python scripts/migrate_charte_v3.py            # applique + QC
    python scripts/migrate_charte_v3.py --dry       # aperçu sans écriture
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "library" / "svt"

# violet v2.7 → charte 2026 (navy + gamme orange + crème)
MAP = {
    "#130226": "#0D1B2A",   # bg deep  (violet profond → Navy 100 %)
    "#0D011A": "#0D1B2A",   # ancien bas de dégradé
    "#2A0A55": "#1A2E4A",   # ancien haut de dégradé
    "#1D0740": "#1A2E4A",   # surface (Navy 85 %)
    "#2A0C57": "#2C4A6E",   # raised  (Navy 65 %)
    "#A63CF2": "#FF6B2B",   # primary (violet EDUAI → Orange 100 %)
    "#7A1AD6": "#CC4D12",   # primaryDeep (début dégradé → orange brûlé)
    "#CE6FF2": "#FF8C42",   # secondary (orchidée → Orange 80 %)
    "#E8E8F2": "#FFF8F0",   # argent → crème
    "#F5F2FB": "#FFFFFF",   # texte lavande → blanc pur
    "#A79BC4": "#C4B5A5",   # muted violet-gris → gris clair chaud
    "#7A6B9E": "#8A7A6E",   # muted slate → gris
    "#F0F0F0": "#FFF8F0",   # argent clair → crème
}

OLD = set(MAP) | {c.lower() for c in MAP}


def migrate(dry: bool = False) -> int:
    files = sorted(TARGET.rglob("*.svg"))
    if not files:
        print(f"migrate ▸ aucun SVG sous {TARGET} — rien à faire")
        return 0
    changed = 0
    for p in files:
        try:
            t = p.read_text(encoding="utf-8")
        except Exception as e:
            print(f"  !! lecture impossible {p.name}: {e}")
            continue
        if not any(c in t or c.lower() in t for c in OLD):
            continue
        new = t
        for old, repl in MAP.items():
            new = new.replace(old, repl).replace(old.lower(), repl)
        if new != t:
            changed += 1
            rel = p.relative_to(ROOT)
            if dry:
                print(f"  [dry] recoloré : {rel}")
            else:
                p.write_text(new, encoding="utf-8")
                print(f"  recoloré : {rel}")
    # QC
    left = []
    for p in files:
        t = p.read_text(encoding="utf-8")
        for c in OLD:
            if c in t:
                left.append((p.name, c))
                break
    print(f"migrate ▸ {changed} schéma(s) recoloré(s) sur {len(files)} SVG"
          + (" (mode dry-run — rien n'a été écrit)" if dry else ""))
    if left:
        print("  ✗ restes de l'ancienne identité :", left[:10])
        return 1
    print("  ✓ plus aucune couleur violette v2.7 dans library/svt")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Migration charte 2026 des schémas SVT")
    ap.add_argument("--dry", action="store_true", help="aperçu sans écriture")
    args = ap.parse_args()
    sys.exit(migrate(args.dry))
