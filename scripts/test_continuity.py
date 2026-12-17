#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tests automatisés Phase F — EDUAI Motion Studio v3.9
Vérifie :
  1. Validité des schémas JSON (storyboard, scene_instructions)
  2. Dépendances entre scènes (pas de cycle, contexte cohérent)
  3. Contraintes de durée (start connecté, total cohérent)
  4. Traçabilité des faits (factsUsed ⊂ lesson.json facts)
"""

import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCHEMAS = os.path.join(ROOT, "schemas")


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def mini_validate(data, schema, path, errors, warnings):
    """Mini-validateur JSON Schema (subset: type, required, properties, items,
    enum, pattern, minLength, minimum, exclusiveMinimum, const)."""
    TYPE_MAP = {
        "object": dict, "array": list, "string": str,
        "number": (int, float), "integer": int, "boolean": bool,
        "null": type(None),
    }

    if "const" in schema and data != schema["const"]:
        errors.append(f"{path}: valeur doit être {schema['const']!r}")
        return
    if "enum" in schema and data not in schema["enum"]:
        errors.append(f"{path}: {data!r} pas dans {schema['enum']}")
        return

    stypes = schema.get("type")
    if stypes:
        if not isinstance(stypes, list):
            stypes = [stypes]
        py_types = tuple(TYPE_MAP[t] for t in stypes if t in TYPE_MAP)
        if py_types and not isinstance(data, py_types):
            errors.append(f"{path}: type {stypes} attendu, trouvé {type(data).__name__}")
            return
        if ("integer" in stypes or "number" in stypes) and isinstance(data, bool):
            errors.append(f"{path}: booléen en position numérique")
            return

    if isinstance(data, str):
        if "minLength" in schema and len(data) < schema["minLength"]:
            errors.append(f"{path}: longueur < {schema['minLength']}")
        if "pattern" in schema:
            import re
            if not re.search(schema["pattern"], data):
                errors.append(f"{path}: ne matche pas {schema['pattern']}")

    if isinstance(data, (int, float)) and not isinstance(data, bool):
        if "minimum" in schema and data < schema["minimum"]:
            errors.append(f"{path}: < {schema['minimum']}")
        if "exclusiveMinimum" in schema and data <= schema["exclusiveMinimum"]:
            errors.append(f"{path}: doit dépasser {schema['exclusiveMinimum']}")

    if isinstance(data, dict):
        for req in schema.get("required", []):
            if req not in data:
                errors.append(f"{path}: champ requis manquant '{req}'")
        for key, sub in schema.get("properties", {}).items():
            if key in data:
                mini_validate(data[key], sub, f"{path}.{key}", errors, warnings)

    if isinstance(data, list):
        if "minItems" in schema and len(data) < schema["minItems"]:
            errors.append(f"{path}: < {schema['minItems']} éléments")
        if "items" in schema:
            for i, item in enumerate(data):
                mini_validate(item, schema["items"], f"{path}[{i}]", errors, warnings)


def test_schemas():
    """Test 1 : validité des schémas JSON."""
    print("=" * 60)
    print("TEST 1 — Validité des schémas JSON")
    print("=" * 60)

    schema_files = [
        "schemas/storyboard.schema.json",
        "schemas/scene_instructions.schema.json",
        "schemas/lesson.schema.json",
        "schemas/scene.schema.json",
        "schemas/brief.schema.json",
    ]
    all_ok = True
    for sf in schema_files:
        path = os.path.join(ROOT, sf)
        try:
            load_json(path)
            print(f"  OK  {sf}")
        except Exception as e:
            print(f"  FAIL {sf}: {e}")
            all_ok = False
    return all_ok


def test_storyboard_conformity(sb_path, lesson_path=None):
    """Test 2 : conformité storyboard à son schéma + règles de continuité."""
    print()
    print("=" * 60)
    print(f"TEST 2 — Conformité storyboard : {os.path.basename(os.path.dirname(sb_path))}")
    print("=" * 60)

    sb = load_json(sb_path)
    schema = load_json(os.path.join(SCHEMAS, "storyboard.schema.json"))

    errors, warnings = [], []
    mini_validate(sb, schema, "$", errors, warnings)

    # Règles de continuité
    scenes = sb.get("scenes", [])
    scene_ids = {s["id"] for s in scenes}
    valid_facts = set()
    if lesson_path and os.path.exists(lesson_path):
        lesson = load_json(lesson_path)
        valid_facts = {f["id"] for f in lesson.get("facts", []) if f.get("id")}

    # Séquence des IDs
    expected = [f"S{i:02d}" for i in range(1, len(scenes) + 1)]
    actual = [s["id"] for s in scenes]
    if actual != expected:
        errors.append(f"IDs non séquentiels : {actual} != {expected}")

    # Continuité temporelle
    t = 0.0
    for s in scenes:
        start = s.get("start", 0)
        dur = s.get("duration", 0)
        if abs(start - t) > 0.05:
            errors.append(f"{s['id']}: start={start} discontinu (attendu {round(t, 2)})")
        t = round(t + dur, 2)
    total = sb.get("totalDuration", -1)
    if abs(total - t) > 0.05:
        errors.append(f"totalDuration {total} != somme réelle {round(t, 2)}")

    # Traçabilité faits
    for s in scenes:
        for fid in s.get("factsUsed", []):
            if fid and valid_facts and fid not in valid_facts:
                errors.append(f"{s['id']}: fait {fid} absent de lesson.json")

    # Prerequisites
    for s in scenes:
        try:
            sid_n = int(s["id"][1:])
        except ValueError:
            sid_n = 0
        for p in s.get("prerequisites", []):
            if p not in scene_ids:
                errors.append(f"{s['id']}: prereq {p} inconnu")
            else:
                try:
                    p_n = int(p[1:])
                except ValueError:
                    p_n = 0
                if p_n >= sid_n:
                    errors.append(f"{s['id']}: prereq {p} pas antérieur")

    # Contexte
    for s in scenes:
        prereqs = s.get("prerequisites", [])
        incoming = s.get("incoming_context", "")
        if prereqs and not incoming.strip():
            warnings.append(f"{s['id']}: prereqs mais incoming_context vide")
        if not prereqs and incoming.strip():
            warnings.append(f"{s['id']}: pas de prereqs mais incoming_context renseigné")

    # Transitions
    for s in scenes:
        tr = s.get("transitions", {}) or {}
        if tr.get("in") == "fade" and tr.get("out") == "fade":
            if s.get("type") not in ("intro", "outro"):
                if not tr.get("in_justification") or not tr.get("out_justification"):
                    warnings.append(f"{s['id']}: fade/fade sans justification")

    print(f"  Scènes : {len(scenes)}")
    print(f"  Durée totale : {t:.1f}s (déclarée {total}s)")
    print(f"  Erreurs : {len(errors)}")
    for e in errors:
        print(f"    FAIL: {e}")
    print(f"  Avertissements : {len(warnings)}")
    for w in warnings:
        print(f"    WARN: {w}")

    return len(errors) == 0


def test_continuity_engine(slug_dir):
    """Test 3 : Continuity Engine."""
    print()
    print("=" * 60)
    print(f"TEST 3 — Continuity Engine : {os.path.basename(slug_dir)}")
    print("=" * 60)

    sb_path = os.path.join(slug_dir, "storyboard.json")
    if not os.path.exists(sb_path):
        print("  SKIP : storyboard.json absent")
        return True

    import subprocess
    result = subprocess.run(
        [sys.executable, "scripts/continuity_engine.py", sb_path],
        capture_output=True, text=True, cwd=ROOT
    )
    print(result.stdout.strip())
    if result.returncode != 0:
        print("  FAIL : Continuity Engine a retourné une erreur")
        return False
    print("  OK : Continuité validée")
    return True


def main():
    all_ok = True

    # Test 1
    all_ok &= test_schemas()

    # Test 2 sur les deux projets de test
    test_cases = [
        ("output/evolution-biologique/storyboard.json",
         "output/evolution-biologique/lesson.json"),
        ("output/la-structure-du-sol/storyboard.json",
         "output/la-structure-du-sol/lesson.json"),
    ]
    for sb_path, lesson_path in test_cases:
        full_sb = os.path.join(ROOT, sb_path)
        full_lesson = os.path.join(ROOT, lesson_path) if lesson_path else None
        if os.path.exists(full_sb):
            all_ok &= test_storyboard_conformity(full_sb, full_lesson)
        else:
            print(f"  SKIP : {sb_path} absent")

    # Test 3
    for slug_dir in ["output/evolution-biologique", "output/la-structure-du-sol"]:
        full = os.path.join(ROOT, slug_dir)
        if os.path.exists(full):
            all_ok &= test_continuity_engine(full)

    print()
    print("=" * 60)
    print("RÉSULTAT GLOBAL :", "TOUS LES TESTS PASSÉS" if all_ok else "ÉCHECS DÉTECTÉS")
    print("=" * 60)
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
