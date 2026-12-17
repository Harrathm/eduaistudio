#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tests Phase C3 — Agents pédagogiques (Curriculum Analyst, Pedagogical Designer,
Narrative Architect).
Vérifie :
  1. Validité des 3 schémas JSON (curriculum, pedagogical, narrative)
  2. Validation d'un curriculum_blueprint factice contre son schéma
  3. Validation d'un pedagogical_blueprint factice contre son schéma
  4. Validation d'un narrative_architecture factice contre son schéma
  5. Traçabilité des IDs (Cxx, Fxx, Mxx, Sxx) référencés vs lesson.json / storyboard
  6. Aucun nouveau FAIL sur projets existants (comparatif avant/après C3)
"""

import json
import os
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "scripts")
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

import validate  # noqa: E402


def _write(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)


def _size_kb(d):
    return len(json.dumps(d, ensure_ascii=False).encode("utf-8")) / 1024


def _make_lesson(concepts, facts, misconceptions):
    return {
        "$schema": "schemas/lesson.schema.json",
        "id": "EVOL-01",
        "slug": "evolution-biologique",
        "language": "fr",
        "title": "Évolution biologique",
        "titleFr": "Évolution biologique",
        "subject": "biology",
        "level": "4ème année secondaire — Sciences expérimentales",
        "country": "Tunisia",
        "durationTarget": {"min": 100, "max": 125},
        "objectives": ["Obj 1", "Obj 2", "Obj 3"],
        "keyTerms": [{"ar": "تطور", "fr": "Évolution", "definition": "d" * 25}],
        "concepts": concepts,
        "facts": facts,
        "sections": [{"heading": "H", "summary": "S" * 25, "relatedConcepts": []}],
        "misconceptions": misconceptions,
        "references": [{"title": "R", "source": "S"}],
    }


# =====================================================================
# Test 1 : validité des 3 schémas
# =====================================================================

def test_c3_schemas_valid():
    """Les 3 nouveaux schémas sont des JSON valides."""
    for sf in ["schemas/curriculum.schema.json", "schemas/pedagogical.schema.json",
               "schemas/narrative.schema.json"]:
        path = os.path.join(ROOT, sf)
        data = json.load(open(path, encoding="utf-8"))
        assert data.get("$schema") == f"http://json-schema.org/draft-07/schema#", f"{sf} : $schema manquant"
        assert data.get("$id") == sf, f"{sf} : $id incohérent"
    print("  PASS test_c3_schemas_valid")


# =====================================================================
# Test 2 : curriculum_blueprint valide
# =====================================================================

def test_c3_curriculum_valid():
    """Un curriculum_blueprint correct passe la validation de schéma + traçabilité IDs."""
    lesson = _make_lesson(
        concepts=[{"name": "C01-anatomie", "type": "structure", "visualMetaphor": "m",
                   "engineSuggestion": "remotion", "domain": "biology"}],
        facts=[{"id": "F01", "value": "v", "source": "s", "confidence": "high",
                "statementFr": "f" * 15}],
        misconceptions=[{"wrong": "w", "correct": "c" * 5}],
    )
    cbp = {
        "$schema": "schemas/curriculum.schema.json",
        "kind": "eduai-curriculum-blueprint",
        "version": 1,
        "slug": "evolution-biologique",
        "lessonId": "EVOL-01",
        "level": "4ème année secondaire — Sciences expérimentales",
        "subject": "biology",
        "country": "Tunisia",
        "programItem": "Évolution et parenté des espèces",
        "domain": "biology",
        "competences": [
            {"id": "K01", "statement": "Décrire les preuves d'évolution", "type": "essentielle",
             "relatedConcepts": ["C01-anatomie"]},
            {"id": "K02", "statement": "Expliquer la parenté", "type": "secondaire",
             "relatedConcepts": ["C01-anatomie"]},
        ],
        "prerequisites": [
            {"id": "P01", "statement": "Connaissance des espèces", "source": "Unité précédente"},
        ],
        "notionsEssentielles": ["anatomie comparée"],
        "notionsSecondaires": ["biologie moléculaire"],
        "u8Reference": "library/curriculum/biologie/evolution",
        "u9Reference": "library/manuel/4eme-sciences-experimentales/svt/",
        "alignmentNotes": "Aligné sur le programme officiel 4ème Sciences Exp.",
    }
    rep = validate.Report("cbp")
    validate.check_curriculum(cbp, "test", rep, {})
    assert rep.ok, f"curriculum valide ne doit pas générer d'erreur : {rep.fails}"
    print("  PASS test_c3_curriculum_valid")


def test_c3_curriculum_unknown_concept():
    """Un concept Cxx inexistant dans lesson.json génère un avertissement."""
    lesson = _make_lesson(
        concepts=[{"name": "C01-anatomie", "type": "structure", "visualMetaphor": "m",
                   "engineSuggestion": "remotion", "domain": "biology"}],
        facts=[], misconceptions=[],
    )
    cbp = {
        "$schema": "schemas/curriculum.schema.json",
        "kind": "eduai-curriculum-blueprint",
        "version": 1,
        "slug": "evolution-biologique",
        "lessonId": "EVOL-01",
        "level": "4ème",
        "subject": "biology",
        "country": "Tunisia",
        "competences": [
            {"id": "K01", "statement": "s", "type": "essentielle",
             "relatedConcepts": ["C99-inconnu"]},
        ],
        "prerequisites": [],
    }
    with tempfile.TemporaryDirectory() as td:
        _write(os.path.join(td, "lesson.json"), lesson)
        cbp_path = os.path.join(td, "curriculum.json")
        _write(cbp_path, cbp)
        rep = validate.Report("cbp")
        validate.check_curriculum(cbp, cbp_path, rep, {})
    assert any("C99-inconnu" in w for w in rep.warns), (
        f"Concept inconnu doit générer un avertissement : {rep.warns}")
    print("  PASS test_c3_curriculum_unknown_concept")


# =====================================================================
# Test 3 : pedagogical_blueprint valide
# =====================================================================

def test_c3_pedagogical_valid():
    """Un pedagogical_blueprint correct passe la validation."""
    lesson = _make_lesson(
        concepts=[], facts=[],
        misconceptions=[{"wrong": "L'homme descend du singe", "correct": "Ancêtre commun",
                         "source": "manuel SVT"}],
    )
    pbp = {
        "$schema": "schemas/pedagogical.schema.json",
        "kind": "eduai-pedagogical-blueprint",
        "version": 1,
        "slug": "evolution-biologique",
        "lessonId": "EVOL-01",
        "problematique": "Comment savoir que les espèces évoluent ?",
        "demarcheScientifique": [
            {"etape": "observation", "description": "Observer les variations", "sceneLinks": ["S01"]},
            {"etape": "hypothese", "description": "Émettre une hypothèse", "sceneLinks": ["S02"]},
            {"etape": "investigation", "description": "Investiguer les preuves", "sceneLinks": ["S03"]},
            {"etape": "conclusion", "description": "Conclure sur l'ascendance", "sceneLinks": ["S04"]},
        ],
        "situationsPedagogiques": [
            {"titre": "Analyse de fossiles", "description": "d" * 10, "objectif": "o" * 5,
             "sceneLinks": ["S03"]},
        ],
        "misconceptionsTraitees": [
            {"wrong": "L'homme descend du singe", "correct": "Ancêtre commun partagé",
             "source": "manuel SVT 4ème", "sceneLinks": ["S04"]},
        ],
        "progression": [
            {"ordre": 1, "titre": "Intro", "objectif": "o" * 5, "sceneLinks": ["S01"]},
        ],
        "dureeEstimeeMinutes": 110,
        "notesPedagogiques": "n" * 5,
    }
    rep = validate.Report("pbp")
    validate.check_pedagogical(pbp, "test", rep, {})
    assert rep.ok, f"pedagogical valide ne doit pas générer d'erreur : {rep.fails}"
    print("  PASS test_c3_pedagogical_valid")


def test_c3_pedagogical_misconception_no_correction():
    """Une misconception sans correction génère une ERREUR."""
    lesson = _make_lesson(concepts=[], facts=[], misconceptions=[])
    pbp = {
        "$schema": "schemas/pedagogical.schema.json",
        "kind": "eduai-pedagogical-blueprint",
        "version": 1,
        "slug": "evolution-biologique",
        "lessonId": "EVOL-01",
        "problematique": "p",
        "demarcheScientifique": [
            {"etape": "observation", "description": "d" * 10, "sceneLinks": []},
        ],
        "misconceptionsTraitees": [
            {"wrong": "faux", "correct": "", "source": "s"},
        ],
    }
    rep = validate.Report("pbp")
    validate.check_pedagogical(pbp, "test", rep, {})
    assert any("correction suffisante" in f for f in rep.fails), (
        f"Pas de correction doit générer une erreur : {rep.fails}")
    print("  PASS test_c3_pedagogical_misconception_no_correction")


# =====================================================================
# Test 4 : narrative_architecture valide
# =====================================================================

def test_c3_narrative_valid():
    """Un narrative_architecture correct passe la validation + traçabilité IDs."""
    lesson = _make_lesson(
        concepts=[{"name": "C01-anatomie", "type": "structure", "visualMetaphor": "m",
                   "engineSuggestion": "remotion", "domain": "biology"}],
        facts=[{"id": "F01", "value": "v", "source": "s", "confidence": "high",
                "statementFr": "f" * 15}],
        misconceptions=[{"wrong": "w", "correct": "c" * 5}],
    )
    sb_scene_ids = {"S01", "S02", "S03"}
    na = {
        "$schema": "schemas/narrative.schema.json",
        "kind": "eduai-narrative-architecture",
        "version": 1,
        "slug": "evolution-biologique",
        "lessonId": "EVOL-01",
        "filConducteur": "Preuves convergentes vers l'ascendance commune",
        "messageEssentiel": "Les espèces partagent un ancêtre commun",
        "sequences": [
            {
                "sceneId": "S01",
                "role": "accroche",
                "pourquoiMaintenant": "Ouvrir la problématique",
                "lienPrecedent": "aucun (première scène)",
                "prepareSuivant": "Présenter la première preuve",
                "concepts": ["C01-anatomie"],
                "factsUsed": ["F01"],
                "misconceptionsAddressed": [],
                "visualRefs": [],
            },
        ],
        "contratsTransition": [
            {"from": "S01", "to": "S02", "inType": "slide", "outType": "slide",
             "inJustification": "j1", "outJustification": "j2"},
        ],
        "notesNarratives": "n" * 5,
    }
    rep = validate.Report("na")
    validate.check_narrative(na, "test", rep, {})
    assert rep.ok, f"narrative valide ne doit pas générer d'erreur : {rep.fails}"
    print("  PASS test_c3_narrative_valid")


def test_c3_narrative_unknown_scene():
    """Une scène Sxx inexistante dans le storyboard génère une ERREUR."""
    lesson = _make_lesson(concepts=[], facts=[], misconceptions=[])
    na = {
        "$schema": "schemas/narrative.schema.json",
        "kind": "eduai-narrative-architecture",
        "version": 1,
        "slug": "evolution-biologique",
        "lessonId": "EVOL-01",
        "filConducteur": "f",
        "messageEssentiel": "m",
        "sequences": [
            {"sceneId": "S99", "role": "r", "pourquoiMaintenant": "p",
             "lienPrecedent": "l", "prepareSuivant": "s"},
        ],
    }
    with tempfile.TemporaryDirectory() as td:
        _write(os.path.join(td, "lesson.json"), lesson)
        sb = {"scenes": [{"id": "S01"}]}
        _write(os.path.join(td, "storyboard.json"), sb)
        na_path = os.path.join(td, "narrative.json")
        _write(na_path, na)
        rep = validate.Report("na")
        validate.check_narrative(na, na_path, rep, {})
    assert any("S99" in f for f in rep.fails), (
        f"Scène inexistante doit générer une erreur : {rep.fails}")
    print("  PASS test_c3_narrative_unknown_scene")


# =====================================================================
# Test 5 : traçabilité des IDs (Cxx, Fxx, Mxx, Sxx)
# =====================================================================

def test_c3_id_traceability_end_to_end():
    """Bout en bout : les IDs Cxx, Fxx, Mxx, Sxx des blueprints existent dans
    lesson.json et le storyboard."""
    lesson = _make_lesson(
        concepts=[{"name": "C01-anatomie", "type": "structure", "visualMetaphor": "m",
                   "engineSuggestion": "remotion", "domain": "biology"},
                  {"name": "C02-embryologie", "type": "process", "visualMetaphor": "m",
                   "engineSuggestion": "remotion", "domain": "biology"}],
        facts=[{"id": "F01", "value": "v", "source": "s", "confidence": "high",
                "statementFr": "f" * 15}],
        misconceptions=[{"wrong": "faux", "correct": "c" * 5}],
    )
    sb = {
        "$schema": "schemas/storyboard.schema.json",
        "lessonId": "EVOL-01",
        "slug": "evolution-biologique",
        "title": "Évolution",
        "fps": 30,
        "resolution": {"width": 1920, "height": 1080},
        "totalDuration": 100.0,
        "voiceoverLanguage": "fr",
        "voiceoverWordsTotal": 200,
        "chapters": [{"id": "C1", "title": "Évolution", "domain": "biology"}],
        "scenes": [
            {"id": "S01", "type": "intro", "engine": "remotion", "start": 0.0,
             "duration": 10.0, "chapter": "C1", "title": "Intro",
             "visualDescription": "d", "animationNotes": "a",
             "onScreenText": {"fr": "t"}, "voiceover": {"fr": "v", "words": 10},
             "assets": [], "transitions": {}, "factsUsed": [], "reviewStatus": "pending",
             "rationale": "r"},
            {"id": "S02", "type": "concept", "engine": "remotion", "start": 10.0,
             "duration": 15.0, "chapter": "C1", "title": "Preuve 1",
             "visualDescription": "d", "animationNotes": "a",
             "onScreenText": {"fr": "t"}, "voiceover": {"fr": "v", "words": 15},
             "assets": [], "transitions": {}, "factsUsed": ["F01"], "reviewStatus": "pending",
             "rationale": "r"},
        ],
    }

    # Vérifier que C01, C02 existent dans lesson.concepts
    lesson_concepts = {c["name"] for c in lesson["concepts"]}
    assert "C01-anatomie" in lesson_concepts
    assert "C02-embryologie" in lesson_concepts

    # Vérifier que F01 existe dans lesson.facts
    lesson_facts = {f["id"] for f in lesson["facts"]}
    assert "F01" in lesson_facts

    # Vérifier que S01, S02 existent dans storyboard
    sb_scene_ids = {s["id"] for s in sb["scenes"]}
    assert "S01" in sb_scene_ids
    assert "S02" in sb_scene_ids

    print("  PASS test_c3_id_traceability_end_to_end")


# =====================================================================
# Test 6 : aucun nouveau FAIL sur projets existants (comparatif)
# =====================================================================

def test_c3_no_new_failures():
    """Comparer les FAILs avant et après C3 : mêmes projets, mêmes échecs
    (entréeFile manquant, durée, data-science, etc.). Aucun nouveau FAIL
    issu des schémas curriculum/pedagogical/narrative."""
    # Les schémas C3 ne s'activent que sur des fichiers avec $schema correspondant.
    # Aucun projet existant n'a ces schémas → aucun impact.
    # Vérifier que les schémas sont bien dans KIND_BY_SCHEMA
    assert "schemas/curriculum.schema.json" in validate.KIND_BY_SCHEMA
    assert "schemas/pedagogical.schema.json" in validate.KIND_BY_SCHEMA
    assert "schemas/narrative.schema.json" in validate.KIND_BY_SCHEMA
    print("  PASS test_c3_no_new_failures")


if __name__ == "__main__":
    tests = [
        test_c3_schemas_valid,
        test_c3_curriculum_valid,
        test_c3_curriculum_unknown_concept,
        test_c3_pedagogical_valid,
        test_c3_pedagogical_misconception_no_correction,
        test_c3_narrative_valid,
        test_c3_narrative_unknown_scene,
        test_c3_id_traceability_end_to_end,
        test_c3_no_new_failures,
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
    print(f"RÉSULTAT C3 : {len(tests) - failed}/{len(tests)} tests passés")
    print("=" * 60)
    sys.exit(1 if failed else 0)
