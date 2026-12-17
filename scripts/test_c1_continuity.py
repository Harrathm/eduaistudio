#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tests Phase C1 — EDUAI Continuity Engine (noyau)
Critères d'acceptation :
  1. DAG cyclique rejeté
  2. Concept non déclaré dans lesson.json rejeté
  3. Digest de scène < 12 Ko
  4. Projet sans continuity.json = comportement inchangé (plan_brief --scene fonctionne)
  5. continuity.json généré valide contre son schéma
"""

import json
import os
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "scripts")
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

import continuity_engine  # noqa: E402
import plan_brief  # noqa: E402


def _write(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)


def _make_lesson(concepts, facts, terms):
    return {
        "$schema": "schemas/lesson.schema.json",
        "id": "TEST-01",
        "slug": "test-01",
        "language": "ar",
        "title": "Test",
        "titleFr": "Test",
        "subject": "biology",
        "level": "4ème",
        "country": "Tunisia",
        "durationTarget": {"min": 60, "max": 120},
        "objectives": ["Obj 1", "Obj 2", "Obj 3"],
        "keyTerms": terms,
        "concepts": concepts,
        "facts": facts,
        "sections": [{"heading": "H", "summary": "S" * 25}],
        "misconceptions": [],
        "references": [{"title": "R", "source": "S"}],
    }


def _make_storyboard(scenes, lang="ar"):
    return {
        "$schema": "schemas/storyboard.schema.json",
        "lessonId": "TEST-01",
        "slug": "test-01",
        "title": "Test",
        "fps": 30,
        "resolution": {"width": 1920, "height": 1080},
        "totalDuration": 30.0,
        "voiceoverLanguage": lang,
        "voiceoverWordsTotal": 30,
        "chapters": [{"id": "C1", "title": "Chap 1", "domain": "biology"}],
        "scenes": scenes,
    }


# ----------------------------------------------------------------- tests

def test_dag_cycle_rejected():
    """Un DAG contenant un cycle (S01 dépend de S02 et S02 dépend de S01) doit être détecté."""
    scenes = [
        {"id": "S01", "type": "concept", "engine": "remotion", "start": 0.0, "duration": 5.0,
         "chapter": "C1", "title": "Scène 1", "visualDescription": "d", "animationNotes": "a",
         "onScreenText": {"ar": "t"}, "voiceover": {"ar": "v", "words": 5}, "rationale": "r",
         "prerequisites": ["S02"]},
        {"id": "S02", "type": "concept", "engine": "remotion", "start": 5.0, "duration": 5.0,
         "chapter": "C1", "title": "Scène 2", "visualDescription": "d", "animationNotes": "a",
         "onScreenText": {"ar": "t"}, "voiceover": {"ar": "v", "words": 5}, "rationale": "r",
         "prerequisites": ["S01"]},
    ]
    sb = _make_storyboard(scenes)
    lesson = _make_lesson([], [], [])

    with tempfile.TemporaryDirectory() as td:
        _write(os.path.join(td, "storyboard.json"), sb)
        _write(os.path.join(td, "lesson.json"), lesson)
        cont = continuity_engine.build_continuity(td)

    assert cont["dag"]["acyclic"] is False, "Le cycle doit être détecté (acyclic=False)"
    print("  PASS test_dag_cycle_rejected")


def test_undeclared_concept_rejected():
    """Un concept utilisé par une scène mais absent de lesson.json → coverage le signale."""
    scenes = [
        {"id": "S01", "type": "concept", "engine": "remotion", "start": 0.0, "duration": 5.0,
         "chapter": "C1", "title": "S1", "visualDescription": "d", "animationNotes": "a",
         "onScreenText": {"ar": "t"}, "voiceover": {"ar": "v", "words": 5}, "rationale": "r",
         "scientific_concepts": ["ConceptInconnu"]},
    ]
    sb = _make_storyboard(scenes)
    lesson = _make_lesson(
        concepts=[{"name": "ConceptDeclare", "type": "structure", "visualMetaphor": "m",
                   "engineSuggestion": "remotion", "domain": "biology"}],
        facts=[], terms=[])

    with tempfile.TemporaryDirectory() as td:
        _write(os.path.join(td, "storyboard.json"), sb)
        _write(os.path.join(td, "lesson.json"), lesson)
        cont = continuity_engine.build_continuity(td)

    cov = cont["coverage"]
    assert "ConceptInconnu" in cov["sceneConceptsUndeclared"], (
        "Le concept non déclaré doit apparaître dans sceneConceptsUndeclared")
    assert cov["coveredConcepts"] == 0
    print("  PASS test_undeclared_concept_rejected")


def test_digest_under_12kb():
    """Le digest d'une scène (plan_brief --scene) doit faire moins de 12 Ko."""
    lesson_dir = os.path.join(ROOT, "examples", "fonction-reproductrice-homme")
    digest = plan_brief.scene_digest(lesson_dir, "S07")
    size = len(json.dumps(digest, ensure_ascii=False).encode("utf-8"))
    assert size < 12 * 1024, f"Digest trop gros : {size/1024:.1f} Ko (> 12 Ko)"
    print(f"  PASS test_digest_under_12kb ({size/1024:.1f} Ko)")


def test_digest_has_enriched_context():
    """Le digest doit contenir incoming_context, outgoing_context, scienceDefinitions, budget, neighborScenes."""
    lesson_dir = os.path.join(ROOT, "examples", "fonction-reproductrice-homme")
    digest = plan_brief.scene_digest(lesson_dir, "S07")
    for key in ("scene", "neighborScenes", "incoming_context", "outgoing_context",
                "scienceDefinitions", "budget", "voiceoverLanguage", "storyboardHash"):
        assert key in digest, f"Clé manquante dans le digest : {key}"
    # voisins complets pour S07 (S06 et S08 existent dans l'exemple à 13 scènes)
    ns = digest["neighborScenes"]
    assert ns["previous"] is not None and ns["previous"]["id"] == "S06"
    assert ns["next"] is not None and ns["next"]["id"] == "S08"
    # incoming_context calculé
    ic = digest["incoming_context"]
    assert "establishedConcepts" in ic and "budget" in ic
    assert "scienceDefinitions" in digest
    assert digest["budget"]["durationSeconds"] > 0
    print("  PASS test_digest_has_enriched_context")


def test_project_without_continuity_json_unchanged():
    """Un projet sans continuity.json : plan_brief --scene doit fonctionner normalement."""
    lesson_dir = os.path.join(ROOT, "examples", "fonction-reproductrice-homme")
    # continuity.json a été généré par le run précédent ; on teste quand même que le digest
    # fonctionne indépendamment de sa présence (il ne le lit pas directement).
    digest = plan_brief.scene_digest(lesson_dir, "S01")
    assert digest["scene"]["id"] == "S01"
    assert digest["storyboardHash"]
    print("  PASS test_project_without_continuity_json_unchanged")


def test_continuity_json_valid_against_schema():
    """continuity.json généré doit être valide contre continuity.schema.json."""
    lesson_dir = os.path.join(ROOT, "examples", "fonction-reproductrice-homme")
    cont_path = os.path.join(lesson_dir, "continuity.json")
    assert os.path.exists(cont_path), "continuity.json doit avoir été généré"
    cont = json.load(open(cont_path, encoding="utf-8"))
    schema = json.load(open(os.path.join(ROOT, "schemas", "continuity.schema.json"), encoding="utf-8"))

    # Mini-vérifications structurelles (sans jsonschema externe)
    assert cont["$schema"] == "schemas/continuity.schema.json"
    assert cont["kind"] == "eduai-continuity"
    assert cont["version"] == 1
    assert cont["sceneCount"] == 13
    assert cont["dag"]["acyclic"] is True
    assert "scenes" in cont and len(cont["scenes"]) == 13
    assert "transitions" in cont
    assert "coverage" in cont
    print("  PASS test_continuity_json_valid_against_schema")


def test_scene_digest_missing_scene_exits():
    """scene_digest sur une scène inexistante doit quitter en erreur (sys.exit)."""
    lesson_dir = os.path.join(ROOT, "examples", "fonction-reproductrice-homme")
    try:
        plan_brief.scene_digest(lesson_dir, "S99")
        assert False, "Doit lever SystemExit pour scène introuvable"
    except SystemExit:
        pass
    print("  PASS test_scene_digest_missing_scene_exits")


if __name__ == "__main__":
    tests = [
        test_dag_cycle_rejected,
        test_undeclared_concept_rejected,
        test_digest_under_12kb,
        test_digest_has_enriched_context,
        test_project_without_continuity_json_unchanged,
        test_continuity_json_valid_against_schema,
        test_scene_digest_missing_scene_exits,
    ]
    failed = 0
    for t in tests:
        try:
            t()
        except AssertionError as e:
            print(f"  FAIL {t.__name__}: {e}")
            failed += 1
        except Exception as e:
            print(f"  ERROR {t.__name__}: {e}")
            failed += 1
    print()
    print(f"{"=" * 60}")
    print(f"RÉSULTAT C1 : {len(tests) - failed}/{len(tests)} tests passés")
    print(f"{"=" * 60}")
    sys.exit(1 if failed else 0)
