#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v3.9 — Moteur de scoring qualité (quality_score.py)
==========================================================================
Calcule la part déterministe du score qualité sur 100 points, à partir des
artefacts du projet (lesson.json, storyboard.json, continuity.json,
visual_continuity_bible.json, brief.json).

Barème (section 14.6 du rapport d'audit Phase A) :
- Exactitude scientifique : 25 pts
- Cohérence pédagogique : 20 pts
- Continuité narrative : 20 pts
- Correspondance narration / animation : 15 pts
- Continuité visuelle : 10 pts
- Rythme audiovisuel : 10 pts

Seuils :
- 90 à 100 : validé
- 80 à 89 : validé conditionnel (corrections mineures tracées)
- moins de 80 : révision obligatoire

Règle de veto impérative : une erreur scientifique majeure ou une contradiction
pédagogique fondamentale entraîne le rejet, quel que soit le score.

Le score n'est JAMAIS une preuve automatique de qualité. Le reviewer doit
saisir la part qualitative avec justification + références de scènes.

Usage :
    python scripts/quality_score.py output/<slug>
    python scripts/quality_score.py output/<slug> --veto --veto-reason "raison" --veto-scene S03
    python scripts/quality_score.py output/<slug> --print
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from datetime import date, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS_DIR = os.path.join(ROOT, "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)
from lang_utils import resolve_lang, lang_preset  # noqa: E402


def log(msg):
    print(f"quality_score ▸ {msg}")


def load_json(path):
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")


def _safe_get(data, *keys, default=None):
    """Accès imbriqué sécurisé à des clés d'un dict."""
    cur = data
    for k in keys:
        if not isinstance(cur, dict) or k not in cur:
            return default
        cur = cur[k]
    return cur


# ------------------------------------------------------------------ Vérifications déterministes (part code)

def check_facts_traceability(scenes, lesson_facts):
    """Chaque fait cité dans factsUsed doit exister dans lesson.json → facts."""
    checked = 0
    passed = 0
    failed = []
    for s in scenes:
        sid = s.get("id", "?")
        for fid in s.get("factsUsed", []) or []:
            checked += 1
            if fid in lesson_facts:
                passed += 1
            else:
                failed.append(f"{sid}: fait '{fid}' absent de lesson.json")
    return {
        "checked": checked, "passed": passed, "failed": len(failed),
        "details": failed,
    }


def check_terms_traceability(scenes, lesson_terms):
    """Chaque terme dans onScreenText.terms doit être dans lesson.json → keyTerms."""
    checked = 0
    passed = 0
    failed = []
    for s in scenes:
        sid = s.get("id", "?")
        for term in (s.get("onScreenText", {}) or {}).get("terms", []) or []:
            checked += 1
            if term in lesson_terms:
                passed += 1
            else:
                failed.append(f"{sid}: terme '{term}' absent de lesson.json → keyTerms")
    return {
        "checked": checked, "passed": passed, "failed": len(failed),
        "details": failed,
    }


def check_dag_validity(scenes):
    """Le graphe dependsOn doit être acyclique et les prerequisites antérieurs."""
    scene_ids = {s.get("id") for s in scenes if s.get("id")}
    id_set = scene_ids
    adj = {}
    for s in scenes:
        sid = s.get("id")
        prereqs = (s.get("prerequisites", []) or []) + (s.get("dependsOn", []) or [])
        adj[sid] = [p for p in prereqs if p in id_set]

    # Acyclicité par DFS (couleurs)
    WHITE, GRAY, BLACK = 0, 1, 2
    color = {sid: WHITE for sid in adj}
    cycle_found = False

    def dfs(u):
        nonlocal cycle_found
        color[u] = GRAY
        for v in adj.get(u, []):
            if v not in color:
                continue
            if color[v] == GRAY:
                cycle_found = True
                return
            if color[v] == WHITE:
                dfs(v)
                if cycle_found:
                    return
        color[u] = BLACK

    for sid in adj:
        if color[sid] == WHITE:
            dfs(sid)
            if cycle_found:
                break

    # Vérifier que les prerequisites sont antérieurs (par ordre d'ID)
    prereq_order_ok = True
    details = []
    for s in scenes:
        sid = s.get("id")
        sid_num = int(sid[1:]) if sid and sid.startswith("S") else 0
        for p in (s.get("prerequisites", []) or []):
            if p in id_set:
                p_num = int(p[1:]) if p.startswith("S") else 0
                if p_num >= sid_num:
                    prereq_order_ok = False
                    details.append(f"{sid}: prerequisite '{p}' n'est pas antérieur")

    checked = 1
    passed = 1 if (not cycle_found and prereq_order_ok) else 0
    failed = 0 if passed else 1
    if cycle_found:
        details.append("cycle détecté dans le graphe de dépendances")

    return {
        "checked": checked, "passed": passed, "failed": failed,
        "details": details,
    }


def check_transitions_mirror(scenes):
    """transitionIn(Sn) doit être le miroir de transitionOut(Sn-1)."""
    checked = 0
    passed = 0
    failed = []
    for i in range(1, len(scenes)):
        cur = scenes[i]
        prev = scenes[i - 1]
        cur_trans = cur.get("transitions", {}) or {}
        prev_trans = prev.get("transitions", {}) or {}
        cur_in = cur_trans.get("in", "fade")
        prev_out = prev_trans.get("out", "fade")
        checked += 1
        if cur_in == prev_out:
            passed += 1
        else:
            failed.append(
                f"{cur.get('id')}: in={cur_in} != out(Sn-1)={prev_out}"
            )
    return {
        "checked": checked, "passed": passed, "failed": len(failed),
        "details": failed,
    }


def check_duration_words_coherence(scenes, wpm):
    """Écart durée déclarée vs formule mots/wpm : <= 20% accepté."""
    checked = 0
    passed = 0
    failed = []
    for s in scenes:
        sid = s.get("id", "?")
        dur = s.get("duration", 0)
        words = (s.get("voiceover", {}) or {}).get("words", 0)
        if dur <= 1.5 or words <= 0:
            continue
        checked += 1
        formule = words * 60 / wpm
        if formule > 0:
            ecart = abs(dur - formule) / formule
            if ecart <= 0.20:
                passed += 1
            else:
                failed.append(
                    f"{sid}: écart durée/mots {ecart:.0%} > 20% "
                    f"(déclarée {dur}s, formule {formule:.1f}s)"
                )
    return {
        "checked": checked, "passed": passed, "failed": len(failed),
        "details": failed,
    }


def check_visual_refs_coherence(scenes, bible_elements):
    """Chaque visualRef cité dans une scène doit exister dans la bible visuelle."""
    checked = 0
    passed = 0
    failed = []
    for s in scenes:
        sid = s.get("id", "?")
        for vr in s.get("visualRefs", []) or []:
            checked += 1
            if vr in bible_elements:
                passed += 1
            else:
                failed.append(f"{sid}: visualRef '{vr}' absent de la bible visuelle")
    return {
        "checked": checked, "passed": passed, "failed": len(failed),
        "details": failed,
    }


def check_objectives_coverage(scenes, lesson_objectives):
    """Chaque objectif de lesson.json doit être couvert par au moins une scène."""
    checked = len(lesson_objectives)
    covered = 0
    failed = []
    for obj in lesson_objectives:
        obj_lower = obj.lower()
        found = False
        for s in scenes:
            rationale = (s.get("rationale") or "").lower()
            narrative_role = (s.get("narrativeRole") or "").lower()
            if obj_lower in rationale or obj_lower in narrative_role:
                found = True
                break
        if found:
            covered += 1
        else:
            failed.append(f"objectif '{obj[:40]}…' non couvert par aucune scène")
    return {
        "checked": checked, "passed": covered, "failed": len(failed),
        "details": failed,
    }


# ------------------------------------------------------------------ Calcul des scores par critère

def _score_from_checks(check_results, max_score):
    """Convertit les résultats de vérifications en score sur max_score."""
    total_checked = sum(c["checked"] for c in check_results.values())
    total_passed = sum(c["passed"] for c in check_results.values())
    if total_checked == 0:
        return max_score, "aucune vérification applicable"
    ratio = total_passed / total_checked
    score = round(ratio * max_score)
    return min(score, max_score), f"{total_passed}/{total_checked} vérifications"


def compute_deterministic_scores(scenes, lesson, bible_elements, wpm):
    """Calcule les scores déterministes pour chaque critère."""
    lesson_facts = {f.get("id") for f in lesson.get("facts", []) if f.get("id")}
    lesson_terms = set()
    for t in lesson.get("keyTerms", []) or []:
        if t.get("ar"):
            lesson_terms.add(t["ar"])
        if t.get("fr"):
            lesson_terms.add(t["fr"])
    lesson_objectives = lesson.get("objectives", []) or []

    checks = {
        "factsTraceability": check_facts_traceability(scenes, lesson_facts),
        "termsTraceability": check_terms_traceability(scenes, lesson_terms),
        "dagValidity": check_dag_validity(scenes),
        "transitionsMirror": check_transitions_mirror(scenes),
        "durationWordsCoherence": check_duration_words_coherence(scenes, wpm),
        "visualRefsCoherence": check_visual_refs_coherence(scenes, bible_elements),
        "objectivesCoverage": check_objectives_coverage(scenes, lesson_objectives),
    }

    # Exactitude scientifique (25) : faits + termes + objectifs
    sci_checks = {
        "factsTraceability": checks["factsTraceability"],
        "termsTraceability": checks["termsTraceability"],
        "objectivesCoverage": checks["objectivesCoverage"],
    }
    scientific_score, sci_just = _score_from_checks(sci_checks, 25)

    # Continuité narrative (20) : DAG + transitions
    narr_checks = {
        "dagValidity": checks["dagValidity"],
        "transitionsMirror": checks["transitionsMirror"],
    }
    narrative_score, narr_just = _score_from_checks(narr_checks, 20)

    # Continuité visuelle (10) : visualRefs
    visual_checks = {
        "visualRefsCoherence": checks["visualRefsCoherence"],
    }
    visual_score, visual_just = _score_from_checks(visual_checks, 10)

    # Rythme audiovisuel (10) : durée/mots
    rhythm_checks = {
        "durationWordsCoherence": checks["durationWordsCoherence"],
    }
    rhythm_score, rhythm_just = _score_from_checks(rhythm_checks, 10)

    # Cohérence pédagogique (20) : partie déterministe = couverture objectifs + DAG
    ped_checks = {
        "objectivesCoverage": checks["objectivesCoverage"],
        "dagValidity": checks["dagValidity"],
    }
    pedagogical_score, ped_just = _score_from_checks(ped_checks, 20)

    # Correspondance narration/animation (15) : partie déterministe = durée/mots
    narr_anim_checks = {
        "durationWordsCoherence": checks["durationWordsCoherence"],
    }
    narration_score, narr_anim_just = _score_from_checks(narr_anim_checks, 15)

    return {
        "scientificAccuracy": {
            "score": scientific_score, "maxScore": 25, "source": "code",
            "justification": sci_just, "sceneReferences": [],
        },
        "pedagogicalCoherence": {
            "score": pedagogical_score, "maxScore": 20, "source": "code",
            "justification": ped_just, "sceneReferences": [],
        },
        "narrativeContinuity": {
            "score": narrative_score, "maxScore": 20, "source": "code",
            "justification": narr_just, "sceneReferences": [],
        },
        "narrationAnimationCorrespondence": {
            "score": narration_score, "maxScore": 15, "source": "code",
            "justification": narr_anim_just, "sceneReferences": [],
        },
        "visualContinuity": {
            "score": visual_score, "maxScore": 10, "source": "code",
            "justification": visual_just, "sceneReferences": [],
        },
        "audiovisualRhythm": {
            "score": rhythm_score, "maxScore": 10, "source": "code",
            "justification": rhythm_just, "sceneReferences": [],
        },
        "deterministicChecks": checks,
    }


# ------------------------------------------------------------------ Point d'entrée

def compute_quality_report(lesson_dir, veto=False, veto_reason="", veto_scene_id=None,
                           veto_fact_id=None, reviewer=""):
    """Calcule le rapport qualité complet pour un projet."""
    sb_path = os.path.join(lesson_dir, "storyboard.json")
    if not os.path.exists(sb_path):
        log(f"storyboard.json introuvable dans {lesson_dir}")
        return None

    sb = load_json(sb_path)
    scenes = sb.get("scenes", []) or []
    lesson_path = os.path.join(lesson_dir, "lesson.json")
    lesson = load_json(lesson_path) or {}

    # Langue et wpm
    lang = sb.get("voiceoverLanguage", "ar")
    preset = lang_preset(lang, {}) or {"wpm": 130}
    wpm = preset.get("wpm", 130)

    # Bible visuelle (optionnelle)
    bible_path = os.path.join(lesson_dir, "visual_continuity_bible.json")
    bible_data = load_json(bible_path) or {}
    bible_elements = {el.get("id"): el for el in bible_data.get("elements", []) if el.get("id")}

    # Scores déterministes
    det = compute_deterministic_scores(scenes, lesson, bible_elements, wpm)

    # Score total déterministe
    total_deterministic = sum(
        det[c]["score"] for c in [
            "scientificAccuracy", "pedagogicalCoherence", "narrativeContinuity",
            "narrationAnimationCorrespondence", "visualContinuity", "audiovisualRhythm",
        ]
    )

    # Construire le rapport
    report = {
        "$schema": "schemas/quality_report.schema.json",
        "kind": "eduai-quality-report",
        "version": 1,
        "slug": sb.get("slug", os.path.basename(os.path.normpath(lesson_dir))),
        "lessonId": lesson.get("id", ""),
        "generatedAt": date.today().isoformat() + "T00:00:00",
        "reviewer": reviewer,
        "overallScore": total_deterministic,
        "thresholds": {
            "validated": "90-100",
            "conditional": "80-89",
            "revision_required": "<80",
        },
        "veto": {
            "applied": bool(veto),
            "reason": veto_reason or "",
            "sceneId": veto_scene_id,
            "factId": veto_fact_id,
        },
        "criteria": {
            "scientificAccuracy": det["scientificAccuracy"],
            "pedagogicalCoherence": det["pedagogicalCoherence"],
            "narrativeContinuity": det["narrativeContinuity"],
            "narrationAnimationCorrespondence": det["narrationAnimationCorrespondence"],
            "visualContinuity": det["visualContinuity"],
            "audiovisualRhythm": det["audiovisualRhythm"],
        },
        "deterministicChecks": det["deterministicChecks"],
        "reviewerNotes": "",
        "finalDecision": "",
        "notAutomaticProof": True,
        "passes": [],
    }

    # Appliquer la règle de veto
    if veto:
        report["veto"]["applied"] = True
        report["veto"]["reason"] = veto_reason
        report["veto"]["sceneId"] = veto_scene_id
        report["veto"]["factId"] = veto_fact_id
        report["status"] = "rejected"
        report["finalDecision"] = "rejected"
    else:
        # Déterminer le statut selon le score
        if total_deterministic >= 90:
            report["status"] = "validated"
        elif total_deterministic >= 80:
            report["status"] = "conditional"
        else:
            report["status"] = "revision_required"

        # Décision par défaut (à affiner par le reviewer)
        if report["status"] == "validated":
            report["finalDecision"] = "approved"
        elif report["status"] == "conditional":
            report["finalDecision"] = "approved_with_corrections"
        else:
            report["finalDecision"] = "revision_required"

    return report


def main():
    ap = argparse.ArgumentParser(description="EDUAI Quality Score — scoring qualité 100 pts")
    ap.add_argument("lesson_dir", help="Dossier du projet (ex: output/pilote-evolution)")
    ap.add_argument("--print", action="store_true", help="Affiche le JSON au lieu de l'écrire")
    ap.add_argument("--veto", action="store_true", help="Appliquer la règle de veto")
    ap.add_argument("--veto-reason", default="", help="Justification du veto")
    ap.add_argument("--veto-scene", default=None, help="Scène concernée par le veto (ex: S03)")
    ap.add_argument("--veto-fact", default=None, help="Fait concerné par le veto (ex: F01)")
    ap.add_argument("--reviewer", default="", help="Nom du reviewer")
    args = ap.parse_args()

    lesson_dir = args.lesson_dir if os.path.isabs(args.lesson_dir) else os.path.join(ROOT, args.lesson_dir)
    if not os.path.isdir(lesson_dir):
        log(f"dossier introuvable: {lesson_dir}")
        sys.exit(1)

    report = compute_quality_report(
        lesson_dir,
        veto=args.veto,
        veto_reason=args.veto_reason,
        veto_scene_id=args.veto_scene,
        veto_fact_id=args.veto_fact,
        reviewer=args.reviewer,
    )
    if report is None:
        sys.exit(1)

    if args.print:
        print(json.dumps(report, ensure_ascii=False, indent=1))
        return

    out_path = os.path.join(lesson_dir, "quality_assurance_report.json")
    save_json(out_path, report)
    log(f"écrit {os.path.relpath(out_path, ROOT)}")
    log(f"score: {report['overallScore']}/100, statut: {report['status']}, veto: {report['veto']['applied']}")


if __name__ == "__main__":
    main()
