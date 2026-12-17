#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tests Phase C1 — EDUAI Continuity Engine (noyau)
Style pytest (fonctions test_*). Exécutable avec `python` directement si pytest
n'est pas installé dans l'environnement.

Critères d'acceptation :
  1. DAG cyclique rejeté
  2. Concept non déclaré dans lesson.json rejeté
  3. Digest de scène < 12 Ko (toutes scènes, fixture + exemple)
  4. Projet sans continuity.json = comportement inchangé
  5. Fixture V3 réelle : continuity.json généré, digest d'une scène du milieu
     contient les concepts et V-refs des ancêtres dans incoming_context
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


def _size(d):
    return len(json.dumps(d, ensure_ascii=False).encode("utf-8"))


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
         "dependsOn": ["S02"]},
        {"id": "S02", "type": "concept", "engine": "remotion", "start": 5.0, "duration": 5.0,
         "chapter": "C1", "title": "Scène 2", "visualDescription": "d", "animationNotes": "a",
         "onScreenText": {"ar": "t"}, "voiceover": {"ar": "v", "words": 5}, "rationale": "r",
         "dependsOn": ["S01"]},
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
    """Un concept utilisé par une scène mais absent de lesson.json → sceneConceptsUndeclared."""
    scenes = [
        {"id": "S01", "type": "concept", "engine": "remotion", "start": 0.0, "duration": 5.0,
         "chapter": "C1", "title": "S1", "visualDescription": "d", "animationNotes": "a",
         "onScreenText": {"ar": "t"}, "voiceover": {"ar": "v", "words": 5}, "rationale": "r",
         "concepts": ["ConceptInconnu"]},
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


def test_digest_all_under_12kb():
    """Le digest de chaque scène (fixture + exemple) doit faire < 12 Ko."""
    # Fixture
    for i in range(1, 7):
        sid = "S%02d" % i
        d = plan_brief.scene_digest("tests/fixtures/storyboard-v3-demo", sid)
        sz = _size(d) / 1024
        assert sz < 12, "Digest %s trop gros : %.2f Ko" % (sid, sz)
    # Exemple
    for i in range(1, 14):
        sid = "S%02d" % i
        d = plan_brief.scene_digest("examples/fonction-reproductrice-homme", sid)
        sz = _size(d) / 1024
        assert sz < 12, "Digest %s trop gros : %.2f Ko" % (sid, sz)
    print("  PASS test_digest_all_under_12kb")


def test_fixture_v3_incoming_context_has_ancestor_concepts_and_vrefs():
    """Fixture V3 : digest de S03 (milieu) — incoming_context contient les
    concepts et V-refs de l'ancêtre S02."""
    d = plan_brief.scene_digest("tests/fixtures/storyboard-v3-demo", "S03")
    ic = d["incoming_context"]
    assert "C01-anatomie-comparee" in ic["establishedConcepts"], (
        "Le concept de l'ancêtre S02 doit figurer dans establishedConcepts")
    assert "V01" in ic["activeVisualRefs"], (
        "La V-ref de l'ancêtre S02 doit figurer dans activeVisualRefs")
    assert d["neighborScenes"]["previous"]["id"] == "S02"
    assert d["neighborScenes"]["next"]["id"] == "S04"
    assert d["outgoing_context"]["newConcepts"] == ["C02-embryologie"]
    print("  PASS test_fixture_v3_incoming_context_has_ancestor_concepts_and_vrefs")


def test_project_without_continuity_json_unchanged():
    """Un projet sans continuity.json : plan_brief --scene fonctionne normalement."""
    d = plan_brief.scene_digest("examples/fonction-reproductrice-homme", "S01")
    assert d["scene"]["id"] == "S01"
    assert d["storyboardHash"]
    print("  PASS test_project_without_continuity_json_unchanged")


def test_continuity_json_valid_against_schema():
    """continuity.json généré pour la fixture est structurellement valide."""
    fixture = "tests/fixtures/storyboard-v3-demo"
    cont_path = os.path.join(fixture, "continuity.json")
    assert os.path.exists(cont_path), "continuity.json doit avoir été généré"
    cont = json.load(open(cont_path, encoding="utf-8"))
    assert cont["$schema"] == "schemas/continuity.schema.json"
    assert cont["kind"] == "eduai-continuity"
    assert cont["version"] == 1
    assert cont["sceneCount"] == 6
    assert cont["dag"]["acyclic"] is True
    assert cont["coverage"]["coveredConcepts"] == 5
    assert len(cont["scenes"]) == 6
    assert len(cont["transitions"]) == 5
    print("  PASS test_continuity_json_valid_against_schema")


def test_scene_digest_missing_scene_exits():
    """scene_digest sur une scène inexistante doit quitter en erreur."""
    try:
        plan_brief.scene_digest("examples/fonction-reproductrice-homme", "S99")
        assert False, "Doit lever SystemExit pour scène introuvable"
    except SystemExit:
        pass
    print("  PASS test_scene_digest_missing_scene_exits")


if __name__ == "__main__":
    tests = [
        test_dag_cycle_rejected,
        test_undeclared_concept_rejected,
        test_digest_all_under_12kb,
        test_fixture_v3_incoming_context_has_ancestor_concepts_and_vrefs,
        test_project_without_continuity_json_unchanged,
        test_continuity_json_valid_against_schema,
        test_scene_digest_missing_scene_exits,
    ]
    failed = 0
    for t in tests:
        try:
            t()
        except AssertionError as e:
            print("  FAIL %s: %s" % (t.__name__, e))
            failed += 1
        except Exception as e:
            print("  ERROR %s: %s" % (t.__name__, e))
            failed += 1
    print()
    print("=" * 60)
    print("RESULTAT C1 : %d/%d tests passes" % (len(tests) - failed, len(tests)))
    print("=" * 60)
    sys.exit(1 if failed else 0)
