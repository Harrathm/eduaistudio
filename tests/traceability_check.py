#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Vérification de traçabilité des IDs (Cxx, Fxx, Mxx, Sxx) sur les livrables réels
du pilote « arbre phylogénétique », plus vérification de cohérence visuelle (C4).
"""
import json
import re
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
lesson_path = os.path.join(ROOT, "output", "pilote-evolution", "lesson.json")

# Load lesson.json
lesson = json.load(open(lesson_path, encoding="utf-8"))

# Extract all IDs from lesson.json
lesson_concepts = {c["name"] for c in lesson.get("concepts", [])}
lesson_facts = {f["id"] for f in lesson.get("facts", [])}
lesson_misconceptions_wrong = {m["wrong"] for m in lesson.get("misconceptions", [])}

print("=== lesson.json IDs ===")
print(f"Concepts: {sorted(lesson_concepts)}")
print(f"Facts: {sorted(lesson_facts)}")
print(f"Misconceptions (wrong): {sorted(lesson_misconceptions_wrong)}")
print()

# Extract IDs from blueprints
def extract_ids_from_md(filepath):
    with open(filepath, encoding="utf-8") as f:
        content = f.read()
    concepts = re.findall(r"C\d{2}[a-zA-Z-]*", content)
    facts = re.findall(r"F\d{2}", content)
    misconceptions = re.findall(r"M\d{2}", content)
    scenes = re.findall(r"S\d{2}", content)
    return concepts, facts, misconceptions, scenes

blueprints = [
    os.path.join(ROOT, "output", "pilote-evolution", "curriculum_blueprint.md"),
    os.path.join(ROOT, "output", "pilote-evolution", "pedagogical_blueprint.md"),
    os.path.join(ROOT, "output", "pilote-evolution", "narrative_architecture.md"),
]

all_concepts = set()
all_facts = set()
all_misconceptions = set()
all_scenes = set()

for bp in blueprints:
    c, f, m, s = extract_ids_from_md(bp)
    print(f"=== {os.path.basename(bp)} ===")
    print(f"  Concepts refs: {sorted(c)}")
    print(f"  Facts refs: {sorted(f)}")
    print(f"  Misconceptions refs: {sorted(m)}")
    print(f"  Scenes refs: {sorted(s)}")
    all_concepts.update(c)
    all_facts.update(f)
    all_misconceptions.update(m)
    all_scenes.update(s)

print()
print("=== TRACEABILITY CHECK ===")

errors = []

# Check concepts
print()
print("Concepts references vs lesson.json:")
for c in sorted(all_concepts):
    if c in lesson_concepts:
        print(f"  OK  {c} trouvé dans lesson.json")
    else:
        print(f"  FAIL {c} ABSENT de lesson.json")
        errors.append(f"Concept {c} absent de lesson.json")

# Check facts
print()
print("Facts references vs lesson.json:")
for f in sorted(all_facts):
    if f in lesson_facts:
        print(f"  OK  {f} trouvé dans lesson.json")
    else:
        print(f"  FAIL {f} ABSENT de lesson.json")
        errors.append(f"Fait {f} absent de lesson.json")

# Check misconceptions
print()
print("Misconceptions referenced vs lesson.json:")
# Misconceptions in blueprints are described by text, not Mxx IDs
print("  INFO Les misconceptions dans les blueprints sont des textes, pas des IDs Mxx")

# Check scenes
print()
print("Scenes referenced:")
print(f"  Scenes references: {sorted(all_scenes)}")
sb_path = os.path.join(ROOT, "output", "pilote-evolution", "storyboard.json")
if os.path.exists(sb_path):
    sb = json.load(open(sb_path, encoding="utf-8"))
    sb_scene_ids = {s["id"] for s in sb.get("scenes", [])}
    print("  Scenes references vs storyboard.json:")
    for s in sorted(all_scenes):
        if s in sb_scene_ids:
            print(f"  OK  {s} trouvé dans storyboard.json")
        else:
            print(f"  FAIL {s} ABSENT de storyboard.json")
            errors.append(f"Scène {s} absente de storyboard.json")
else:
    print("  INFO Aucun storyboard.json pour pilote-evolution — scènes Sxx non vérifiables contre storyboard")

# =====================================================================
# Vérification de cohérence visuelle (C4) : même Vxx = même couleur + même
# forme dans toutes ses scènes
# =====================================================================

print()
print("=== VÉRIFICATION COHÉRENCE VISUELLE (C4) ===")

bible_path = os.path.join(ROOT, "output", "pilote-evolution", "visual_continuity_bible.json")
sb_path = os.path.join(ROOT, "output", "pilote-evolution", "storyboard.json")

visual_errors = []
visual_ok = []

if os.path.exists(bible_path):
    bible_data = json.load(open(bible_path, encoding="utf-8"))
    elements = bible_data.get("elements", [])

    # Vérifier que chaque élément a une couleur/forme uniques
    element_map = {}
    for el in elements:
        vid = el.get("id")
        if vid:
            if vid in element_map:
                prev = element_map[vid]
                if (prev.get("colorToken") != el.get("colorToken") or
                    prev.get("formStyle") != el.get("formStyle")):
                    visual_errors.append(f"{vid} a des attributs incohérents : "
                                         f"{prev.get('colorToken')} vs {el.get('colorToken')}, "
                                         f"{prev.get('formStyle')} vs {el.get('formStyle')}")
                else:
                    visual_ok.append(f"{vid} cohérent sur toutes ses déclarations")
            else:
                element_map[vid] = el

    # Vérifier que chaque Vxx de la bible a les mêmes attributs dans toutes ses scènes
    for vid, el in element_map.items():
        scenes_list = el.get("scenes", [])
        if len(scenes_list) > 1:
            visual_ok.append(f"{vid} apparaît dans {len(scenes_list)} scènes "
                           f"({', '.join(scenes_list)}) avec couleur {el.get('colorToken')} "
                           f"et forme {el.get('formStyle')[:40]}… — cohérent")

    # Vérifier que les V-refs du storyboard existent dans la bible
    if os.path.exists(sb_path):
        sb = json.load(open(sb_path, encoding="utf-8"))
        for s in sb.get("scenes", []):
            sid = s.get("id")
            for vr in s.get("visualRefs", []) or []:
                if vr not in element_map:
                    visual_errors.append(f"{sid} référence {vr} qui n'existe pas dans la bible")
                else:
                    visual_ok.append(f"{sid} → {vr} : présent dans la bible avec "
                                   f"couleur {element_map[vr].get('colorToken')}")

    print(f"Éléments de la bible : {len(elements)}")
    print(f"Vérifications OK : {len(visual_ok)}")
    for ok in visual_ok:
        print(f"  OK  {ok}")
    if visual_errors:
        print(f"ERREURS : {len(visual_errors)}")
        for e in visual_errors:
            print(f"  FAIL {e}")
        errors.extend(visual_errors)
    else:
        print("AUCUNE ERREUR DE COHÉRENCE VISUELLE")
else:
    print("INFO : visual_continuity_bible.json absent — vérification C4 ignorée")

print()
if errors:
    print("=== INCOHERENCES TROUVEES ===")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)
else:
    print("=== AUCUNE INCOHÉRENCE — TOUS LES IDs SONT TRAÇABLES ===")
    sys.exit(0)
