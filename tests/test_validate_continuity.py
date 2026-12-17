#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tests Phase C2 — Gardiens étendus validate.py (continuité V3)
Style pytest (fonctions test_*). Exécutable avec `python` directement.

Un test positif ET un test négatif par contrôle (C2-1 à C2-8).
Golden test : fixture storyboard-v3-demo passe en --strict-v3.
Variante cassée : fait inexistant, transitions non miroir, cycle → échec avec message précis.
"""

import json
import os
import sys
import subprocess
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "scripts")
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

import validate  # noqa: E402


def _write(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)


def _make_report(name="test"):
    return validate.Report(name)


def _make_lesson(terms, facts):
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
        "objectives": ["O1", "O2", "O3"],
        "keyTerms": terms,
        "concepts": [],
        "facts": facts,
        "sections": [{"heading": "H", "summary": "S" * 25}],
        "misconceptions": [],
        "references": [{"title": "R", "source": "S"}],
    }


def _make_scene(sid, terms=None, facts_used=None, deps=None, trans=None,
                narrative_role=None, prepares=None, incoming=None, duration=10.0,
                words=20, chapter="C1", stype="concept"):
    scene = {
        "id": sid,
        "type": stype,
        "engine": "remotion",
        "start": 0.0,
        "duration": duration,
        "chapter": chapter,
        "title": f"Scène {sid}",
        "visualDescription": "d",
        "animationNotes": "a",
        "onScreenText": {
            "fr": "texte",
            "terms": terms or [],
        },
        "voiceover": {
            "fr": "v",
            "words": words,
        },
        "assets": [],
        "transitions": trans or {},
        "factsUsed": facts_used or [],
        "reviewStatus": "pending",
        "rationale": "r",
    }
    if narrative_role is not None:
        scene["narrativeRole"] = narrative_role
    if incoming is not None:
        scene["incoming_context"] = incoming
    if deps is not None:
        scene["prerequisites"] = deps
    if prepares:
        if "transitions" not in scene or not scene["transitions"]:
            scene["transitions"] = {}
        scene["transitions"]["prepares_next_scene"] = prepares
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


def _run_v3(data, lesson=None, config=None, strict=False):
    """Exécute check_storyboard_continuity + check_storyboard_continuity_v3
    sur un storyboard donné (pour couvrir C2-1 qui est dans l'original)."""
    rep = _make_report("test")
    sdir = tempfile.mkdtemp()
    sb_path = os.path.join(sdir, "storyboard.json")
    _write(sb_path, data)
    if lesson is not None:
        _write(os.path.join(sdir, "lesson.json"), lesson)
    if config is None:
        config = {}
    validate.check_storyboard_continuity(data, sb_path, rep, config)
    validate.check_storyboard_continuity_v3(data, sb_path, rep, config)
    return rep


def _run_validate_cli(args, cwd=ROOT):
    """Lance validate.py en subprocess et retourne (rc, stdout)."""
    cmd = [sys.executable, "scripts/validate.py"] + args
    p = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd)
    return p.returncode, p.stdout


# =====================================================================
# C2-1 : factsUsed -> lesson.facts (déjà dans check_storyboard_continuity 8a)
# =====================================================================

def test_c2_1_facts_used_valid():
    """POSITIF : factsUsed cité existe dans lesson.facts → pas d'erreur."""
    lesson = _make_lesson(
        terms=[{"ar": "T1", "fr": "Terme 1", "definition": "d" * 25}],
        facts=[{"id": "F01", "value": "v", "source": "s", "confidence": "high",
                "statementFr": "f" * 15}],
    )
    scenes = [_make_scene("S01", facts_used=["F01"], terms=["T1"])]
    sb = _make_storyboard(scenes)
    rep = _run_v3(sb, lesson=lesson)
    fails = [f for f in rep.fails if "F01" in f or "fait" in f.lower()]
    assert not fails, f"F01 existant ne doit pas générer d'erreur : {fails}"
    print("  PASS test_c2_1_facts_used_valid")


def test_c2_1_facts_used_invalid():
    """NÉGATIF : factsUsed cite un fait inexistant → ERREUR."""
    lesson = _make_lesson(
        terms=[{"ar": "T1", "fr": "Terme 1", "definition": "d" * 25}],
        facts=[{"id": "F01", "value": "v", "source": "s", "confidence": "high",
                "statementFr": "f" * 15}],
    )
    scenes = [_make_scene("S01", facts_used=["F99"], terms=["T1"])]
    sb = _make_storyboard(scenes)
    rep = _run_v3(sb, lesson=lesson)
    assert any("F99" in f for f in rep.fails), f"F99 inexistant doit générer une erreur : {rep.fails}"
    print("  PASS test_c2_1_facts_used_invalid")


# =====================================================================
# C2-2 : termes onScreenText -> lesson.keyTerms
# =====================================================================

def test_c2_2_terms_resolved():
    """POSITIF : terme présent dans lesson.keyTerms → pas d'avertissement."""
    lesson = _make_lesson(
        terms=[{"ar": "T1", "fr": "Terme 1", "definition": "d" * 25}],
        facts=[],
    )
    scenes = [_make_scene("S01", terms=["T1"], facts_used=[])]
    sb = _make_storyboard(scenes)
    rep = _run_v3(sb, lesson=lesson)
    warns = [w for w in rep.warns if "non résolu" in w]
    assert not warns, f"T1 résolu ne doit pas générer d'avertissement : {warns}"
    print("  PASS test_c2_2_terms_resolved")


def test_c2_2_terms_unresolved():
    """NÉGATIF : terme absent de lesson.keyTerms → AVERTISSEMENT."""
    lesson = _make_lesson(
        terms=[{"ar": "T1", "fr": "Terme 1", "definition": "d" * 25}],
        facts=[],
    )
    scenes = [_make_scene("S01", terms=["INCONNU"], facts_used=[])]
    sb = _make_storyboard(scenes)
    rep = _run_v3(sb, lesson=lesson)
    assert any("INCONNU" in w and "non résolu" in w for w in rep.warns), (
        f"TERME INCONNU doit générer un avertissement : {rep.warns}")
    print("  PASS test_c2_2_terms_unresolved")


# =====================================================================
# C2-3 : DAG cycle
# =====================================================================

def test_c2_3_dag_acyclic():
    """POSITIF : DAG sans cycle → pas d'erreur."""
    lesson = _make_lesson(terms=[], facts=[])
    scenes = [
        _make_scene("S01", deps=[], facts_used=[]),
        _make_scene("S02", deps=["S01"], facts_used=[]),
        _make_scene("S03", deps=["S02"], facts_used=[]),
    ]
    sb = _make_storyboard(scenes)
    rep = _run_v3(sb, lesson=lesson)
    assert not any("cycle" in f.lower() for f in rep.fails), (
        f"DAG acyclique ne doit pas générer d'erreur : {rep.fails}")
    print("  PASS test_c2_3_dag_acyclic")


def test_c2_3_dag_cycle():
    """NÉGATIF : S01 dépend de S02 et S02 dépend de S01 → ERREUR cycle."""
    lesson = _make_lesson(terms=[], facts=[])
    scenes = [
        _make_scene("S01", deps=["S02"], facts_used=[]),
        _make_scene("S02", deps=["S01"], facts_used=[]),
    ]
    sb = _make_storyboard(scenes)
    rep = _run_v3(sb, lesson=lesson)
    assert any("cycle" in f.lower() for f in rep.fails), (
        f"Cycle doit générer une erreur : {rep.fails}")
    print("  PASS test_c2_3_dag_cycle")


# =====================================================================
# C2-4 : miroir des transitions in(Sn) == out(Sn-1)
# =====================================================================

def test_c2_4_transition_mirror_ok():
    """POSITIF : in(S02) == out(S01) → pas d'avertissement."""
    lesson = _make_lesson(terms=[], facts=[])
    scenes = [
        _make_scene("S01", trans={"in": "fade", "out": "slide"}, facts_used=[]),
        _make_scene("S02", trans={"in": "slide", "out": "fade"}, facts_used=[]),
    ]
    sb = _make_storyboard(scenes)
    rep = _run_v3(sb, lesson=lesson)
    warns = [w for w in rep.warns if "miroir" in w]
    assert not warns, f"Miroir respecté ne doit pas générer d'avertissement : {warns}"
    print("  PASS test_c2_4_transition_mirror_ok")


def test_c2_4_transition_mirror_broken():
    """NÉGATIF : in(S02)=fade != out(S01)=slide → AVERTISSEMENT."""
    lesson = _make_lesson(terms=[], facts=[])
    scenes = [
        _make_scene("S01",
                    trans={"in": "fade", "out": "slide",
                           "in_justification": "j1", "out_justification": "j2"},
                    facts_used=[]),
        _make_scene("S02",
                    trans={"in": "fade", "out": "fade",
                           "in_justification": "j3", "out_justification": "j4"},
                    facts_used=[]),
    ]
    sb = _make_storyboard(scenes)
    rep = _run_v3(sb, lesson=lesson)
    assert any("miroir" in w for w in rep.warns), (
        f"Miroir brisé doit générer un avertissement : {rep.warns}")
    print("  PASS test_c2_4_transition_mirror_broken")


# =====================================================================
# C2-5 : fondu par défaut à partir de 3e scène consécutive même chapitre
# =====================================================================

def test_c2_5_fade_two_scenes_ok():
    """POSITIF : 2 scènes consécutives fade/fade → pas d'avertissement."""
    lesson = _make_lesson(terms=[], facts=[])
    scenes = [
        _make_scene("S01", trans={"in": "fade", "out": "fade",
                                  "in_justification": "j1", "out_justification": "j2"},
                    facts_used=[], chapter="C1"),
        _make_scene("S02", trans={"in": "fade", "out": "fade",
                                  "in_justification": "j1", "out_justification": "j2"},
                    facts_used=[], chapter="C1"),
    ]
    sb = _make_storyboard(scenes)
    rep = _run_v3(sb, lesson=lesson)
    warns = [w for w in rep.warns if "consécutives" in w]
    assert not warns, f"2 scènes fade/fade justifiées ne doivent pas générer d'avertissement : {warns}"
    print("  PASS test_c2_5_fade_two_scenes_ok")


def test_c2_5_fade_three_scenes_unjustified():
    """NÉGATIF : 3 scènes consécutives fade/fade avec clés de justification présentes mais vides → AVERTISSEMENT."""
    lesson = _make_lesson(terms=[], facts=[])
    scenes = [
        _make_scene("S01",
                    trans={"in": "fade", "out": "fade",
                           "in_justification": "", "out_justification": ""},
                    facts_used=[], chapter="C1"),
        _make_scene("S02",
                    trans={"in": "fade", "out": "fade",
                           "in_justification": "", "out_justification": ""},
                    facts_used=[], chapter="C1"),
        _make_scene("S03",
                    trans={"in": "fade", "out": "fade",
                           "in_justification": "", "out_justification": ""},
                    facts_used=[], chapter="C1"),
    ]
    sb = _make_storyboard(scenes)
    rep = _run_v3(sb, lesson=lesson)
    assert any("consécutives" in w for w in rep.warns), (
        f"3 scènes fade/fade non justifiées doivent générer un avertissement : {rep.warns}")
    print("  PASS test_c2_5_fade_three_scenes_unjustified")


# =====================================================================
# C2-6 : trois réponses narratives
# =====================================================================

def test_c2_6_narrative_complete():
    """POSITIF : narrativeRole + prepares_next_scene + incoming_context → pas d'avertissement."""
    lesson = _make_lesson(terms=[], facts=[])
    scenes = [
        _make_scene("S01", narrative_role="accroche", prepares="lie le sujet à S02",
                    incoming="contexte de début", facts_used=[],
                    trans={"in": "fade", "out": "slide",
                           "in_justification": "ouverture", "out_justification": "glissement"}),
    ]
    sb = _make_storyboard(scenes)
    rep = _run_v3(sb, lesson=lesson)
    warns = [w for w in rep.warns if "narrative" in w.lower() or "préparation" in w]
    assert not warns, f"Narration complète ne doit pas générer d'avertissement : {warns}"
    print("  PASS test_c2_6_narrative_complete")


def test_c2_6_narrative_missing():
    """NÉGATIF : champs narratifs présents mais vides → AVERTISSEMENTS.
    Le garde active C2-6 car les clés existent (même vides)."""
    lesson = _make_lesson(terms=[], facts=[])
    scenes = [
        _make_scene("S01", narrative_role="", prepares="", incoming="",
                    facts_used=[], trans={"in": "fade", "out": "slide",
                                          "in_justification": "j1", "out_justification": "j2"}),
    ]
    # Forcer les clés narratives présentes mais vides
    scenes[0]["narrativeRole"] = ""
    scenes[0]["transitions"]["prepares_next_scene"] = ""
    scenes[0]["incoming_context"] = ""
    sb = _make_storyboard(scenes)
    rep = _run_v3(sb, lesson=lesson)
    assert any("pourquoi maintenant" in w or "lien au précédent" in w for w in rep.warns), (
        f"Narrative vide doit générer un avertissement : {rep.warns}")
    assert any("préparation du suivant" in w for w in rep.warns), (
        f"Préparation vide doit générer un avertissement : {rep.warns}")
    print("  PASS test_c2_6_narrative_missing")


# =====================================================================
# C2-7 : cohérence durée / mots / respiration (écart > 20 %)
# Cas S11 : 33 mots / 22 s, formule ~17 s (ar, wpm=130)
# =====================================================================

def test_c2_7_duration_words_consistent():
    """POSITIF : durée proche de la formule → pas d'avertissement."""
    lesson = _make_lesson(terms=[], facts=[])
    # 20 mots @ 130 wpm = 9.2 s. Durée 10 s → écart < 20 %
    scenes = [_make_scene("S01", duration=10.0, words=20, facts_used=[],
                          narrative_role="test V3")]
    sb = _make_storyboard(scenes)
    rep = _run_v3(sb, lesson=lesson)
    warns = [w for w in rep.warns if "écart durée/mots" in w]
    assert not warns, f"Écart < 20% ne doit pas générer d'avertissement : {warns}"
    print("  PASS test_c2_7_duration_words_consistent")


def test_c2_7_duration_words_inconsistent():
    """NÉGATIF : écart > 20 % (cas S11 : 33 mots / 22 s, formule ~15.2 s) → AVERTISSEMENT."""
    lesson = _make_lesson(terms=[], facts=[])
    # 33 mots @ 130 wpm = 15.2 s. Durée déclarée 22 s → écart 44 % > 20 %
    scenes = [_make_scene("S11", duration=22.0, words=33, facts_used=[],
                          narrative_role="test V3")]
    sb = _make_storyboard(scenes)
    rep = _run_v3(sb, lesson=lesson)
    assert any("écart durée/mots" in w for w in rep.warns), (
        f"Écart > 20% doit générer un avertissement : {rep.warns}")
    print("  PASS test_c2_7_duration_words_inconsistent")


# =====================================================================
# C2-8 : visualRefs vs bible visuelle (si elle existe)
# =====================================================================

def test_c2_8_visual_refs_in_bible():
    """POSITIF : visualRef présent dans la bible → pas d'avertissement."""
    lesson = _make_lesson(terms=[], facts=[])
    scenes = [_make_scene("S01", facts_used=[])]
    scenes[0]["visualRefs"] = ["V01"]
    sb = _make_storyboard(scenes)
    # Créer une bible au format éléments (C4)
    sdir = tempfile.mkdtemp()
    _write(os.path.join(sdir, "storyboard.json"), sb)
    _write(os.path.join(sdir, "lesson.json"), lesson)
    _write(os.path.join(sdir, "visual_continuity_bible.json"),
           {"elements": [{"id": "V01", "colorToken": "brand.primary"},
                         {"id": "V02", "colorToken": "domain.biology"}]})
    rep = validate.Report("test")
    validate.check_storyboard_continuity_v3(sb, os.path.join(sdir, "storyboard.json"), rep, {})
    warns = [w for w in rep.warns if "visualRef" in w and "absent" in w]
    assert not warns, f"V01 dans la bible ne doit pas générer d'avertissement : {warns}"
    print("  PASS test_c2_8_visual_refs_in_bible")


def test_c2_8_visual_refs_not_in_bible():
    """NÉGATIF : visualRef absent de la bible → AVERTISSEMENT."""
    lesson = _make_lesson(terms=[], facts=[])
    scenes = [_make_scene("S01", facts_used=[])]
    scenes[0]["visualRefs"] = ["V99"]
    sb = _make_storyboard(scenes)
    sdir = tempfile.mkdtemp()
    _write(os.path.join(sdir, "storyboard.json"), sb)
    _write(os.path.join(sdir, "lesson.json"), lesson)
    _write(os.path.join(sdir, "visual_continuity_bible.json"),
           {"elements": [{"id": "V01", "colorToken": "brand.primary"},
                         {"id": "V02", "colorToken": "domain.biology"}]})
    rep = validate.Report("test")
    validate.check_storyboard_continuity_v3(sb, os.path.join(sdir, "storyboard.json"), rep, {})
    assert any("V99" in w and "absent" in w for w in rep.warns), (
        f"V99 absent de la bible doit générer un avertissement : {rep.warns}")
    print("  PASS test_c2_8_visual_refs_not_in_bible")


def test_c2_8_color_token_not_theme():
    """NÉGATIF : colorToken non conforme (pas un jeton du thème) → AVERTISSEMENT."""
    lesson = _make_lesson(terms=[], facts=[])
    scenes = [_make_scene("S01", facts_used=[])]
    sb = _make_storyboard(scenes)
    sdir = tempfile.mkdtemp()
    _write(os.path.join(sdir, "storyboard.json"), sb)
    _write(os.path.join(sdir, "lesson.json"), lesson)
    _write(os.path.join(sdir, "visual_continuity_bible.json"),
           {"elements": [{"id": "V01", "colorToken": "ma.couleur.inventee"}]})  # pas un jeton du thème
    rep = validate.Report("test")
    validate.check_storyboard_continuity_v3(sb, os.path.join(sdir, "storyboard.json"), rep, {})
    assert any("n'est pas un jeton de couleur du thème" in w for w in rep.warns), (
        f"colorToken non conforme doit générer un avertissement : {rep.warns}")
    print("  PASS test_c2_8_color_token_not_theme")


def test_c2_8_forbidden_motif():
    """NÉGATIF : motif interdit (glow) dans formStyle → AVERTISSEMENT."""
    lesson = _make_lesson(terms=[], facts=[])
    scenes = [_make_scene("S01", facts_used=[])]
    sb = _make_storyboard(scenes)
    sdir = tempfile.mkdtemp()
    _write(os.path.join(sdir, "storyboard.json"), sb)
    _write(os.path.join(sdir, "lesson.json"), lesson)
    _write(os.path.join(sdir, "visual_continuity_bible.json"),
           {"elements": [{"id": "V01", "colorToken": "brand.primary",
                          "formStyle": "cercle avec glow et halo"}]})
    rep = validate.Report("test")
    validate.check_storyboard_continuity_v3(sb, os.path.join(sdir, "storyboard.json"), rep, {})
    assert any("motif interdit" in w and "glow" in w for w in rep.warns), (
        f"motif glow interdit doit générer un avertissement : {rep.warns}")
    print("  PASS test_c2_8_forbidden_motif")


def test_c2_8_color_form_collision_warn():
    """NÉGATIF : deux éléments Vxx avec même couleur+forme → AVERTISSEMENT (défaut)."""
    lesson = _make_lesson(terms=[], facts=[])
    scenes = [_make_scene("S01", facts_used=[])]
    sb = _make_storyboard(scenes)
    sdir = tempfile.mkdtemp()
    _write(os.path.join(sdir, "storyboard.json"), sb)
    _write(os.path.join(sdir, "lesson.json"), lesson)
    _write(os.path.join(sdir, "visual_continuity_bible.json"),
           {"elements": [
               {"id": "V01", "colorToken": "brand.primary", "formStyle": "cercle plat 24px"},
               {"id": "V02", "colorToken": "brand.primary", "formStyle": "cercle plat 24px"},
           ]})
    rep = validate.Report("test")
    validate.check_storyboard_continuity_v3(sb, os.path.join(sdir, "storyboard.json"), rep, {})
    assert any("collision visuelle" in w for w in rep.warns), (
        f"collision couleur+forme doit générer un avertissement : {rep.warns}")
    assert not rep.fails, "sans --strict-v3, la collision ne doit pas être une erreur"
    print("  PASS test_c2_8_color_form_collision_warn")


def test_c2_8_color_form_collision_strict():
    """NÉGATIF : deux éléments Vxx avec même couleur+forme → ERREUR en --strict-v3."""
    lesson = _make_lesson(terms=[], facts=[])
    scenes = [_make_scene("S01", facts_used=[])]
    sb = _make_storyboard(scenes)
    sdir = tempfile.mkdtemp()
    _write(os.path.join(sdir, "storyboard.json"), sb)
    _write(os.path.join(sdir, "lesson.json"), lesson)
    _write(os.path.join(sdir, "visual_continuity_bible.json"),
           {"elements": [
               {"id": "V01", "colorToken": "brand.primary", "formStyle": "cercle plat 24px"},
               {"id": "V02", "colorToken": "brand.primary", "formStyle": "cercle plat 24px"},
           ]})
    rep = validate.Report("test")
    validate.check_storyboard_continuity_v3(sb, os.path.join(sdir, "storyboard.json"), rep, {},
                                            strict_v3=True)
    assert any("collision visuelle" in f for f in rep.fails), (
        f"collision couleur+forme doit être une ERREUR en --strict-v3 : {rep.fails}")
    print("  PASS test_c2_8_color_form_collision_strict")


# =====================================================================
# Golden test : fixture storyboard-v3-demo passe en --strict-v3
# =====================================================================

def test_golden_fixture_strict_v3():
    """GOLDEN : la fixture V3 ne génère aucun échec C2 structurel en --strict-v3.
    Les avertissements de qualité (écart durée/mots, fade, narration) peuvent
    rester sur une démo de continuité — ils ne bloquent pas."""
    fixture = os.path.join(ROOT, "tests", "fixtures", "storyboard-v3-demo")
    sb_path = os.path.join(fixture, "storyboard.json")
    lesson_path = os.path.join(fixture, "lesson.json")
    assert os.path.exists(sb_path), "fixture storyboard.json absent"
    assert os.path.exists(lesson_path), "fixture lesson.json absent"
    rc, out = _run_validate_cli([sb_path, lesson_path, "--strict-v3"])
    # Échecs C2 structurels (bloquants même sans --strict-v3) :
    c2_structural_keywords = ["cycle", "non résolu", "absent de visual_continuity_bible",
                              "F99", "INCONNU"]
    c2_fails = [l for l in out.splitlines() if "FAIL:" in l and
                any(k in l for k in c2_structural_keywords)]
    assert not c2_fails, f"Aucun échec C2 structurel attendu sur la fixture : {c2_fails}"
    print("  PASS test_golden_fixture_strict_v3")


# =====================================================================
# Variante cassée : fait inexistant + transitions non miroir + cycle
# =====================================================================

def test_broken_variant_fails_with_precise_message():
    """VARIANTE CASSÉE : fait inexistant + cycle + miroir brisé → échecs précis."""
    lesson = _make_lesson(
        terms=[{"ar": "T1", "fr": "Terme 1", "definition": "d" * 25}],
        facts=[{"id": "F01", "value": "v", "source": "s", "confidence": "high",
                "statementFr": "f" * 15}],
    )
    scenes = [
        _make_scene("S01", terms=["INCONNU"],
                    deps=["S02"],
                    trans={"in": "fade", "out": "fade",
                           "in_justification": "j1", "out_justification": "j2"},
                    narrative_role="", prepares="", incoming=""),
        # F99 et INCONNU injectés ci-dessous
    ]
    # Forcer faitsUsed et termes invalides sur S01
    scenes[0]["factsUsed"] = ["F99"]
    scenes[0]["onScreenText"]["terms"] = ["INCONNU"]
    scenes[0]["prerequisites"] = ["S02"]
    scenes.append(_make_scene("S02", facts_used=[], terms=["T1"],
                              deps=["S01"],
                              trans={"in": "slide", "out": "fade",
                                     "in_justification": "j3", "out_justification": "j4"},
                              narrative_role="", prepares="", incoming=""))
    sb = _make_storyboard(scenes)
    # Test en direct via check_storyboard_continuity_v3 + check_storyboard_continuity
    rep = validate.Report("broken")
    sdir = tempfile.mkdtemp()
    sb_path = os.path.join(sdir, "storyboard.json")
    _write(sb_path, sb)
    _write(os.path.join(sdir, "lesson.json"), lesson)
    validate.check_storyboard_continuity(sb, sb_path, rep, {})
    validate.check_storyboard_continuity_v3(sb, sb_path, rep, {})
    # Vérifications précises
    assert any("F99" in f for f in rep.fails), f"F99 inexistant doit être une erreur : {rep.fails}"
    assert any("cycle" in f.lower() for f in rep.fails), f"Cycle doit être une erreur : {rep.fails}"
    assert any("INCONNU" in w for w in rep.warns), f"INCONNU doit être un avertissement : {rep.warns}"
    assert any("miroir" in w for w in rep.warns), f"Miroir brisé doit être un avertissement : {rep.warns}"
    print("  PASS test_broken_variant_fails_with_precise_message")


if __name__ == "__main__":
    tests = [
        test_c2_1_facts_used_valid,
        test_c2_1_facts_used_invalid,
        test_c2_2_terms_resolved,
        test_c2_2_terms_unresolved,
        test_c2_3_dag_acyclic,
        test_c2_3_dag_cycle,
        test_c2_4_transition_mirror_ok,
        test_c2_4_transition_mirror_broken,
        test_c2_5_fade_two_scenes_ok,
        test_c2_5_fade_three_scenes_unjustified,
        test_c2_6_narrative_complete,
        test_c2_6_narrative_missing,
        test_c2_7_duration_words_consistent,
        test_c2_7_duration_words_inconsistent,
        test_c2_8_visual_refs_in_bible,
        test_c2_8_visual_refs_not_in_bible,
        test_c2_8_color_token_not_theme,
        test_c2_8_forbidden_motif,
        test_golden_fixture_strict_v3,
        test_broken_variant_fails_with_precise_message,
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
    print(f"RÉSULTAT C2 : {len(tests) - failed}/{len(tests)} tests passés")
    print("=" * 60)
    sys.exit(1 if failed else 0)
