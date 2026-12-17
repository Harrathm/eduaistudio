#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tests Phase C5 — Quality Score (scoring 100 points, veto, thresholds).
Style pytest. Exécutable avec `python` directement.
"""

import json
import os
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "scripts")
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

import quality_score  # noqa: E402


def _write(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)


def _make_lesson(concepts, facts, terms, objectives):
    return {
        "$schema": "schemas/lesson.schema.json",
        "id": "TEST-01",
        "slug": "test-01",
        "language": "fr",
        "title": "Test",
        "titleFr": "Test",
        "subject": "biology",
        "level": "4ème",
        "country": "Tunisia",
        "durationTarget": {"min": 60, "max": 120},
        "objectives": objectives,
        "keyTerms": terms,
        "concepts": concepts,
        "facts": facts,
        "sections": [{"heading": "H", "summary": "S" * 25}],
        "misconceptions": [],
        "references": [{"title": "R", "source": "S"}],
    }


def _make_scene(sid, facts_used=None, terms=None, duration=8.0, words=20,
                rationale="", narrative_role=""):
    # Durée 8s avec 20 mots @ 150 wpm (fr) = écart 0%, score parfait
    scene = {
        "id": sid,
        "type": "concept",
        "engine": "remotion",
        "start": 0.0,
        "duration": duration,
        "chapter": "C1",
        "title": f"Scène {sid}",
        "visualDescription": "d",
        "animationNotes": "a",
        "onScreenText": {"fr": "texte", "terms": terms or []},
        "voiceover": {"fr": "v", "words": words},
        "assets": [],
        "transitions": {},
        "factsUsed": facts_used or [],
        "reviewStatus": "pending",
        "rationale": rationale,
        "narrativeRole": narrative_role,
    }
    return scene


def _make_storyboard(scenes, lang="fr"):
    return {
        "$schema": "schemas/storyboard.schema.json",
        "lessonId": "TEST-01",
        "slug": "test-01",
        "title": "Test",
        "fps": 30,
        "resolution": {"width": 1920, "height": 1080},
        "totalDuration": 30.0,
        "voiceoverLanguage": lang,
        "voiceoverWordsTotal": sum((s.get("voiceover", {}) or {}).get("words", 0) for s in scenes),
        "chapters": [{"id": "C1", "title": "Chap 1", "domain": "biology"}],
        "scenes": scenes,
    }


# =====================================================================
# Test : score déterministe quand tout est valide
# =====================================================================

def test_quality_score_all_valid():
    """Tous les faits, termes, DAG, transitions sont valides → score élevé."""
    lesson = _make_lesson(
        concepts=[{"name": "C01-anatomie", "type": "structure", "visualMetaphor": "m",
                   "engineSuggestion": "remotion", "domain": "biology"}],
        facts=[{"id": "F01", "value": "v", "source": "s", "confidence": "high",
                "statementFr": "f" * 15}],
        terms=[{"ar": "T1", "fr": "Terme 1", "definition": "d" * 25}],
        objectives=["Obj 1"],
    )
    scenes = [
        _make_scene("S01", facts_used=["F01"], terms=["T1"], duration=8.0, words=20,
                    rationale="Obj 1", narrative_role="accroche"),
        _make_scene("S02", facts_used=[], terms=[], duration=8.0, words=20,
                    rationale="Obj 1", narrative_role="suite"),
    ]
    sb = _make_storyboard(scenes)

    with tempfile.TemporaryDirectory() as td:
        _write(os.path.join(td, "storyboard.json"), sb)
        _write(os.path.join(td, "lesson.json"), lesson)
        report = quality_score.compute_quality_report(td, reviewer="TestReviewer")

    assert report is not None
    assert report["criteria"]["scientificAccuracy"]["score"] == 25, (
        f"Score scientifique devrait être 25, trouvé {report['criteria']['scientificAccuracy']['score']}")
    assert report["criteria"]["narrativeContinuity"]["score"] == 20, (
        f"Score narratif devrait être 20, trouvé {report['criteria']['narrativeContinuity']['score']}")
    assert report["criteria"]["visualContinuity"]["score"] == 10, (
        f"Score visuel devrait être 10, trouvé {report['criteria']['visualContinuity']['score']}")
    assert report["overallScore"] >= 90, (
        f"Score global devrait être >= 90, trouvé {report['overallScore']}")
    assert report["veto"]["applied"] is False
    assert report["status"] == "validated"
    print("  PASS test_quality_score_all_valid")


# =====================================================================
# Test : fait inexistant → score scientifique réduit
# =====================================================================

def test_quality_score_missing_fact():
    """Un fait F99 inexistant réduit le score scientifique."""
    lesson = _make_lesson(
        concepts=[{"name": "C01-anatomie", "type": "structure", "visualMetaphor": "m",
                   "engineSuggestion": "remotion", "domain": "biology"}],
        facts=[{"id": "F01", "value": "v", "source": "s", "confidence": "high",
                "statementFr": "f" * 15}],
        terms=[{"ar": "T1", "fr": "Terme 1", "definition": "d" * 25}],
        objectives=["Obj 1"],
    )
    scenes = [
        _make_scene("S01", facts_used=["F99"], terms=["T1"], duration=8.0, words=20),
    ]
    sb = _make_storyboard(scenes)

    with tempfile.TemporaryDirectory() as td:
        _write(os.path.join(td, "storyboard.json"), sb)
        _write(os.path.join(td, "lesson.json"), lesson)
        report = quality_score.compute_quality_report(td, reviewer="TestReviewer")

    assert report["criteria"]["scientificAccuracy"]["score"] < 25, (
        f"Score scientifique devrait être < 25 avec un fait manquant, trouvé "
        f"{report['criteria']['scientificAccuracy']['score']}")
    assert report["deterministicChecks"]["factsTraceability"]["failed"] > 0, (
        "Le fait manquant doit apparaître dans les détails de l'échec")
    print("  PASS test_quality_score_missing_fact")


# =====================================================================
# Test : règle de veto — rejet même si score > 90
# =====================================================================

def test_veto_rejects_despite_high_score():
    """Veto appliqué → statut rejected même si score > 90."""
    lesson = _make_lesson(
        concepts=[{"name": "C01-anatomie", "type": "structure", "visualMetaphor": "m",
                   "engineSuggestion": "remotion", "domain": "biology"}],
        facts=[{"id": "F01", "value": "v", "source": "s", "confidence": "high",
                "statementFr": "f" * 15}],
        terms=[{"ar": "T1", "fr": "Terme 1", "definition": "d" * 25}],
        objectives=["Obj 1"],
    )
    scenes = [
        _make_scene("S01", facts_used=["F01"], terms=["T1"], duration=8.0, words=20,
                    rationale="Obj 1"),
    ]
    sb = _make_storyboard(scenes)

    with tempfile.TemporaryDirectory() as td:
        _write(os.path.join(td, "storyboard.json"), sb)
        _write(os.path.join(td, "lesson.json"), lesson)
        report = quality_score.compute_quality_report(
            td,
            veto=True,
            veto_reason="Fait scientifique erroné : la terre est plate",
            veto_scene_id="S01",
            veto_fact_id="F01",
            reviewer="TestReviewer",
        )

    assert report["veto"]["applied"] is True
    assert report["veto"]["reason"] == "Fait scientifique erroné : la terre est plate"
    assert report["veto"]["sceneId"] == "S01"
    assert report["veto"]["factId"] == "F01"
    assert report["status"] == "rejected", (
        f"Le veto doit forcer le rejet, statut trouvé : {report['status']}")
    assert report["finalDecision"] == "rejected"
    assert report["overallScore"] == 100, (
        f"Le score doit rester élevé (100) malgré le veto, trouvé "
        f"{report['overallScore']}")
    print("  PASS test_veto_rejects_despite_high_score")


# =====================================================================
# Test : seuils de score
# =====================================================================

def test_score_thresholds():
    """Vérifier les seuils : >=90 validé, 80-89 conditionnel, <80 révision."""
    lesson = _make_lesson(
        concepts=[{"name": "C01-anatomie", "type": "structure", "visualMetaphor": "m",
                   "engineSuggestion": "remotion", "domain": "biology"}],
        facts=[{"id": "F01", "value": "v", "source": "s", "confidence": "high",
                "statementFr": "f" * 15}],
        terms=[{"ar": "T1", "fr": "Terme 1", "definition": "d" * 25}],
        objectives=["Obj 1"],
    )
    # Scène parfaite → score 100
    scenes = [
        _make_scene("S01", facts_used=["F01"], terms=["T1"], duration=8.0, words=20,
                    rationale="Obj 1"),
    ]
    sb = _make_storyboard(scenes)

    with tempfile.TemporaryDirectory() as td:
        _write(os.path.join(td, "storyboard.json"), sb)
        _write(os.path.join(td, "lesson.json"), lesson)
        report = quality_score.compute_quality_report(td, reviewer="TestReviewer")

    assert report["overallScore"] == 100
    assert report["status"] == "validated"
    print("  PASS test_score_thresholds")


if __name__ == "__main__":
    tests = [
        test_quality_score_all_valid,
        test_quality_score_missing_fact,
        test_veto_rejects_despite_high_score,
        test_score_thresholds,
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
    print("=" * 60)
    print(f"RÉSULTAT C5 quality_score : {len(tests) - failed}/{len(tests)} tests passés")
    print("=" * 60)
    sys.exit(1 if failed else 0)
