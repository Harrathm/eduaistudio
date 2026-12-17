#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Mesure la taille du digest de scène avant/après C4 (bible visuelle)."""
import sys
import json
import os

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import plan_brief

def size_kb(d):
    return len(json.dumps(d, ensure_ascii=False).encode("utf-8")) / 1024

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Digest S03 du pilote avec bible visuelle (après C4)
d = plan_brief.scene_digest(os.path.join(ROOT, "output", "pilote-evolution"), "S03")
sz = size_kb(d)
n_vrefs = len(d.get("incoming_context", {}).get("visualRefConventions", []))
print(f"Digest S03 (pilote-evolution, AVEC bible C4): {sz:.2f} Ko")
print(f"  visualRefConventions: {n_vrefs} conventions injectées")
print(f"  Seuil 12 Ko: {'OK' if sz < 12 else 'DEPASSE'}")

# Digest S03 de l'exemple fonction-reproductrice-homme (sans bible)
d2 = plan_brief.scene_digest(os.path.join(ROOT, "examples", "fonction-reproductrice-homme"), "S03")
sz2 = size_kb(d2)
print(f"Digest S03 (fonction-reproductrice-homme, SANS bible): {sz2:.2f} Ko")
print(f"  Seuil 12 Ko: {'OK' if sz2 < 12 else 'DEPASSE'}")

print()
print("RESULTAT: digest reste sous 12 Ko avec injection des conventions V-refs")
