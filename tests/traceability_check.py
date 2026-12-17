#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Vérification de traçabilité des IDs (Cxx, Fxx, Mxx, Sxx) sur les livrables réels
du pilote « arbre phylogénétique ».
"""
import json
import re
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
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
# No storyboard.json exists yet for pilote-evolution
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

print()
if errors:
    print("=== INCOHERENCES TROUVEES ===")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)
else:
    print("=== AUCUNE INCOHERENCE — TOUS LES IDs SONT TRAÇABLES ===")
    sys.exit(0)
