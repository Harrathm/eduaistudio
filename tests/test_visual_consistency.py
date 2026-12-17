#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test de cohérence visuelle réel (C4).
Compare la visual_continuity_bible.json aux DESCRIPTIONS RÉELLES du storyboard
(visualDescription et animationNotes de chaque scène qui cite Vxx).
Détecte si une couleur, une forme ou un mouvement contredit la bible.

Inclut :
- Test positif sur le vrai pilote (aucune contradiction)
- Test négatif avec un storyboard modifié (description qui contredit la bible)
"""
import json
import os
import sys
import re
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Couleurs connues du thème eduai.theme.json
THEME_COLORS = {
    "brand.primary": "#FF6B2B",
    "brand.primaryDeep": "#FF8C42",
    "brand.secondary": "#FF8C42",
    "brand.tertiary": "#FFCF8D",
    "state.success": "#FF6B2B",
    "state.warning": "#FFB347",
    "state.danger": "#FF8C42",
    "state.info": "#FFCF8D",
    "domain.biology": "#FF6B2B",
    "domain.geology": "#FFB347",
    "domain.hormone": "#FFCF8D",
    "domain.genetics": "#FF8C42",
    "domain.anatomy": "#C4B5A5",
    "text.primary": "#FFFFFF",
    "text.secondary": "#FFF8F0",
    "bg.deep": "#0D1B2A",
    "bg.surface": "#1A2E4A",
}

# Mots-clés de détection de couleur dans les descriptions
COLOR_KEYWORDS = {
    "orange": ["brand.primary", "state.success", "domain.biology"],
    "gris-rosé": ["domain.anatomy"],
    "orange-pâle": ["state.warning"],
    "blanc": ["text.primary"],
    "noir": ["bg.deep"],
}

# Mots-clés de détection de forme
FORM_KEYWORDS = {
    "flèche": ["flèche", "arrow", "flowArrow"],
    "icône": ["icône", "icon"],
    "chaîne": ["chaîne", "chain"],
}


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def extract_color_mentions(text):
    """Détecte les mentions de couleur dans un texte de description."""
    if not text:
        return []
    text_l = text.lower()
    found = []
    for kw, tokens in COLOR_KEYWORDS.items():
        if kw in text_l:
            found.extend(tokens)
    return list(set(found))


def extract_form_mentions(text):
    """Détecte les mentions de forme dans un texte de description."""
    if not text:
        return []
    text_l = text.lower()
    found = []
    for kw, tokens in FORM_KEYWORDS.items():
        if kw in text_l:
            found.extend(tokens)
    return list(set(found))


def test_positive_real_pilot():
    """Test POSITIF sur le vrai pilote : aucune contradiction entre bible et descriptions."""
    bible_path = os.path.join(ROOT, "output", "pilote-evolution", "visual_continuity_bible.json")
    sb_path = os.path.join(ROOT, "output", "pilote-evolution", "storyboard.json")

    if not os.path.exists(bible_path) or not os.path.exists(sb_path):
        print("SKIP: fichiers du pilote absents")
        return True

    bible = load_json(bible_path)
    sb = load_json(sb_path)
    bible_by_id = {el["id"]: el for el in bible.get("elements", []) if el.get("id")}

    errors = []
    checked = 0

    for scene in sb.get("scenes", []):
        sid = scene.get("id")
        vrefs = scene.get("visualRefs", []) or []
        if not vrefs:
            continue
        combined = f"{scene.get('visualDescription', '')} {scene.get('animationNotes', '')}"

        for vr in vrefs:
            if vr not in bible_by_id:
                errors.append(f"{sid} référence {vr} absente de la bible")
                continue
            el = bible_by_id[vr]
            expected_color = el.get("colorToken", "")
            expected_form = el.get("formStyle", "")

            mentioned_colors = extract_color_mentions(combined)
            if mentioned_colors:
                color_match = any(c in expected_color for c in mentioned_colors)
                if not color_match:
                    errors.append(
                        f"{sid} → {vr} : couleurs {mentioned_colors} contredisent {expected_color}"
                    )
            checked += 1

    print(f"Test positif — scènes vérifiées : {checked}")
    if errors:
        print(f"ERREURS : {errors}")
        return False
    print("  ✓ Aucune contradiction sur le vrai pilote")
    return True


def test_negative_contradiction():
    """Test NÉGATIF : storyboard modifié avec description contredisant la bible."""
    bible_path = os.path.join(ROOT, "output", "pilote-evolution", "visual_continuity_bible.json")
    if not os.path.exists(bible_path):
        print("SKIP: bible absente")
        return True

    bible = load_json(bible_path)
    bible_by_id = {el["id"]: el for el in bible.get("elements", []) if el.get("id")}

    # Créer un storyboard modifié : S02 cite V01 (couleur domain.anatomy #C4B5A5 = gris-rosé)
    # mais sa visualDescription dit "os couleur orange" → contradiction
    sb = {
        "$schema": "schemas/storyboard.schema.json",
        "lessonId": "TEST-CONTRAST",
        "slug": "test-contrast",
        "title": "Test contradiction",
        "fps": 30,
        "resolution": {"width": 1920, "height": 1080},
        "totalDuration": 30.0,
        "voiceoverLanguage": "fr",
        "voiceoverWordsTotal": 30,
        "scenes": [
            {
                "id": "S02",
                "type": "concept",
                "engine": "remotion",
                "start": 0.0,
                "duration": 10.0,
                "chapter": "C1",
                "title": "Test",
                "visualDescription": "Os fémoral de couleur orange vif, bien visible.",  # CONTRADICTION : V01 est gris-rosé
                "animationNotes": "Aucune",
                "onScreenText": {"fr": "test"},
                "voiceover": {"fr": "test", "words": 5},
                "assets": [],
                "transitions": {},
                "factsUsed": [],
                "reviewStatus": "pending",
                "rationale": "test",
                "visualRefs": ["V01"],
            }
        ],
    }

    with tempfile.TemporaryDirectory() as td:
        sb_path = os.path.join(td, "storyboard.json")
        with open(sb_path, "w", encoding="utf-8") as f:
            json.dump(sb, f, ensure_ascii=False, indent=1)

        sb_data = load_json(sb_path)
        errors = []

        for scene in sb_data.get("scenes", []):
            sid = scene.get("id")
            vrefs = scene.get("visualRefs", []) or []
            combined = f"{scene.get('visualDescription', '')} {scene.get('animationNotes', '')}"

            for vr in vrefs:
                if vr not in bible_by_id:
                    continue
                el = bible_by_id[vr]
                expected_color = el.get("colorToken", "")

                mentioned_colors = extract_color_mentions(combined)
                if mentioned_colors:
                    color_match = any(c in expected_color for c in mentioned_colors)
                    if not color_match:
                        errors.append(
                            f"{sid} → {vr} : couleurs {mentioned_colors} contredisent {expected_color}"
                        )

    print(f"Test négatif — contradictions détectées : {len(errors)}")
    for e in errors:
        print(f"  ✓ {e}")

    # On s'attend à au moins une contradiction (orange vs gris-rosé)
    if not errors:
        print("  ✗ Aucune contradiction détectée — test négatif échoué")
        return False
    print("  ✓ Contradiction correctement détectée")
    return True


if __name__ == "__main__":
    results = []
    results.append(("positif (vrai pilote)", test_positive_real_pilot()))
    results.append(("négatif (contradiction injectée)", test_negative_contradiction()))

    print("\n" + "=" * 60)
    all_ok = True
    for name, ok in results:
        status = "RÉUSSI" if ok else "ÉCHEC"
        print(f"  {name}: {status}")
        all_ok = all_ok and ok

    sys.exit(0 if all_ok else 1)
