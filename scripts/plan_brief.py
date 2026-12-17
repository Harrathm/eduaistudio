#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v3.6 — Mémoire de projet compacte (brief.json)
==================================================================
Remplace, pour tous les agents LLM, la lecture de fichiers volumineux
(video.properties.json 19KB + exemple storyboard 30KB + theme 8KB)
par un digest déterministe d'environ 3KB — calculé par code, jamais par LLM.

Modes :
    python scripts/plan_brief.py output/<slug>              # écrit/rafraîchit brief.json
    python scripts/plan_brief.py output/<slug> --print      # imprime le digest (stdout)
    python scripts/plan_brief.py output/<slug> --scene S06  # imprime UNE scène compacte
                                                            # (+ index global d'une ligne par scène)

Règle d'or (v3.6) : après TOUTE modification de storyboard.json ou de lesson.json,
régénérer le brief avant de distribuer une tâche à un agent — le brief porte
storyboardHash : s'il est périmé il est marqué "stale": true.
"""
import argparse
import hashlib
import json
import os
import sys
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS_DIR = os.path.join(ROOT, "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)
from lang_utils import resolve_lang, lang_preset  # noqa: E402

# v3.9 — Continuity Engine : réutilise le calcul déterministe du graphe et
# des contexts entrant/sortant (pas de duplication de code).
try:
    from continuity_engine import build_dag, compute_scenes  # noqa: E402
    _CONTINUITY_AVAILABLE = True
except ImportError:  # pragma: no cover — fichier absent en dehors du dépôt
    build_dag = None
    compute_scenes = None
    _CONTINUITY_AVAILABLE = False


def log(msg):
    print(f"brief ▸ {msg}")


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def words(text):
    return len([w for w in (text or "").split() if w.strip()])


def build_brief(lesson_dir):
    sb_path = os.path.join(lesson_dir, "storyboard.json")
    sb = load_json(sb_path) if os.path.exists(sb_path) else None
    lesson_path = os.path.join(lesson_dir, "lesson.json")
    lesson = load_json(lesson_path) if os.path.exists(lesson_path) else {}

    video = load_json(os.path.join(ROOT, "config", "video.properties.json"))
    theme = load_json(os.path.join(ROOT, "config", "eduai.theme.json"))

    lang_key = resolve_lang(sb) if sb else (lesson.get("language") or "ar")
    preset = lang_preset(lang_key)

    # format actif du storyboard (brand-standard par défaut)
    fmt_name = (sb or {}).get("format", "brand-standard")
    fmts = video.get("storyboardFormats", {})
    fmt = fmts.get(fmt_name, {})

    # palette compacte — uniquement les couleurs de décision (le reste reste dans theme.ts)
    c = theme.get("colors", {})
    brand = {
        "bgDeep": c.get("bg", {}).get("deep"),
        "bgSurface": c.get("bg", {}).get("surface"),
        "primary": c.get("brand", {}).get("primary"),
        "primarySoft": c.get("brand", {}).get("secondary"),
        "textPrimary": c.get("text", {}).get("primary"),
        "textSecondary": c.get("text", {}).get("secondary"),
        "typography": theme.get("typography", {}),
    }

    plans = []
    for p in fmt.get("plans", []):
        plans.append({
            "plan": p.get("plan"),
            "sceneType": p.get("sceneType"),
            "window": p.get("window"),
            "duration": p.get("duration"),
        })

    motion = video.get("motion", {})
    motion_digest = {
        "easingName": motion.get("easingName"),
        "staggerFrames": motion.get("staggerFrames"),
        "zoomMax": motion.get("zoomMax"),
        "cutCadenceSeconds": motion.get("cutCadenceSeconds", motion.get("cutCadence")),
        "genericMaxFrames": motion.get("genericMaxFrames"),
    }

    brief = {
        "$schema": "schemas/brief.schema.json",
        "kind": "eduai-project-brief",
        "version": 1,
        "generatedAt": date.today().isoformat(),
        "slug": (sb or lesson or {}).get("slug", os.path.basename(os.path.normpath(lesson_dir))),
        "language": {
            "key": lang_key,
            "direction": preset["direction"],
            "voiceTag": preset.get("voiceTag"),
            "wpm": preset["wpm"],
        },
        "format": {
            "name": fmt_name,
            "totalDuration": fmt.get("totalDuration"),
            "sceneBounds": fmt.get("scene", {}),
            "voiceoverWords": fmt.get("voiceoverWords", {}),
            "quizScenes": fmt.get("quizScenes"),
            "plans": plans,
        },
        "motion": motion_digest,
        "brand": brand,
        "lessonReady": bool(lesson),
        "storyboardReady": bool(sb),
    }

    sb_hash = None
    if sb:
        sb_hash = hashlib.sha256(
            json.dumps(sb, ensure_ascii=False, sort_keys=True).encode("utf-8")
        ).hexdigest()[:16]

        chapters = {ch.get("id"): ch.get("title", "") for ch in sb.get("chapters", [])}
        index = []
        approved = 0
        for s in sb.get("scenes", []):
            if s.get("reviewStatus") == "approved":
                approved += 1
            index.append({
                "id": s["id"],
                "type": s.get("type", ""),
                "engine": s["engine"],
                "plan": s.get("plan"),
                "duration": s["duration"],
                "words": words((s.get("voiceover") or {}).get(lang_key, "")),
                "chapter": chapters.get(s.get("chapter"), ""),
                "title": s.get("title", ""),
            })
        brief["sceneIndex"] = index
        brief["totals"] = {
            "scenes": len(index),
            "approved": approved,
            "durationSeconds": sb.get("totalDuration"),
            "words": sum(i["words"] for i in index),
        }
        # v3.9 — Digest de continuité (EDUAI Continuity Engine)
        continuity_scenes = []
        transition_summary = {"fade": 0, "slide": 0, "pop": 0, "none": 0, "zoom": 0, "wipe": 0, "cut": 0}
        fact_traceability = {"total": 0, "valid": 0, "missing": 0}
        lesson_fact_ids = set()
        lesson_path = os.path.join(lesson_dir, "lesson.json")
        if os.path.exists(lesson_path):
            try:
                lesson = load_json(lesson_path)
                lesson_fact_ids = {f.get("id") for f in lesson.get("facts", []) if f.get("id")}
            except Exception:
                lesson = {}
        for s in sb.get("scenes", []):
            trans = s.get("transitions", {}) or {}
            tin = trans.get("in", "fade")
            tout = trans.get("out", "fade")
            transition_summary[tin] = transition_summary.get(tin, 0) + 1
            transition_summary[tout] = transition_summary.get(tout, 0) + 1
            for fid in s.get("factsUsed", []):
                fact_traceability["total"] += 1
                if lesson_fact_ids and fid in lesson_fact_ids:
                    fact_traceability["valid"] += 1
                else:
                    fact_traceability["missing"] += 1
            continuity_scenes.append({
                "id": s["id"],
                "prerequisites": s.get("prerequisites", []),
                "incoming_context": s.get("incoming_context", ""),
                "outgoing_context": s.get("outgoing_context", ""),
                "learning_objective": s.get("learning_objective", ""),
                "scientific_concepts": s.get("scientific_concepts", []),
                "factsUsed": s.get("factsUsed", []),
                "transition_in": tin,
                "transition_out": tout,
            })
        brief["continuity"] = {
            "sceneCount": len(continuity_scenes),
            "scenesWithPrerequisites": sum(1 for c in continuity_scenes if c["prerequisites"]),
            "scenesWithIncomingContext": sum(1 for c in continuity_scenes if c["incoming_context"].strip()),
            "transitionSummary": transition_summary,
            "factTraceability": fact_traceability,
            "scenes": continuity_scenes,
        }
        brief["storyboardHash"] = sb_hash
        brief["stale"] = False
    return brief


def _truncate(text, n=200):
    """Tronque un texte pour les voisins complets du digest (maîtrise de la taille)."""
    if not text:
        return ""
    text = str(text)
    return text if len(text) <= n else text[:n] + "…"


def _science_definitions(lesson, scene):
    """Définitions lesson.json des termes et faits utilisés par une scène (P1)."""
    defs = []
    seen = set()
    terms = (scene.get("onScreenText", {}) or {}).get("terms", []) or []
    vo = scene.get("voiceover", {}) or {}
    for k in ("ar", "fr", "en"):
        if isinstance(vo.get(k), str):
            for t in lesson.get("keyTerms", []) or []:
                ar = t.get("ar", "")
                if ar and ar in vo[k] and ar not in seen:
                    defs.append({
                        "term": ar,
                        "fr": t.get("fr", ""),
                        "definition": t.get("definition", ""),
                    })
                    seen.add(ar)
    fact_ids = {f.get("id"): f for f in lesson.get("facts", []) if f.get("id")}
    for fid in scene.get("factsUsed", []) or []:
        f = fact_ids.get(fid)
        if f and fid not in seen:
            stmt = f.get("statementAr") or f.get("statementFr") or f.get("statementEn", "")
            defs.append({
                "term": fid,
                "fr": "",
                "definition": stmt,
            })
            seen.add(fid)
    return defs


def scene_digest(lesson_dir, sid):
    """
    Une seule scène, enrichie par le Continuity Engine (v3.9).

    Retourne :
      - scene            : scène complète (storyboard)
      - neighborScenes   : Sxx-1 et Sxx+1 complets (voiceover, visualDescription,
                           animationNotes, onScreenText, transitions)
      - neighbors        : index global d'une ligne par scène (rétrocompatibilité)
      - incoming_context : notions établies, refs visuels en vigueur, définitions
                           science, faits, budget timing (calculés par le moteur)
      - outgoing_context : nouveaux concepts, refs visuels, prépare le suivant
      - scienceDefinitions : définitions lesson.json des termes/faits de la scène
      - budget           : durée, mots, wpm, respiration
      - voiceoverLanguage, storyboardHash
    """
    sb = load_json(os.path.join(lesson_dir, "storyboard.json"))
    lang_key = resolve_lang(sb)
    lesson_path = os.path.join(lesson_dir, "lesson.json")
    lesson = load_json(lesson_path) if os.path.exists(lesson_path) else {}
    chapters = {ch.get("id"): ch.get("title", "") for ch in sb.get("chapters", [])}

    scenes = sb.get("scenes", []) or []
    target = None
    target_idx = None
    for i, s in enumerate(scenes):
        if s["id"] == sid:
            target = dict(s)
            target["chapterTitle"] = chapters.get(s.get("chapter"), "")
            target_idx = i
            break
    if target is None:
        ids = ", ".join(s.get("id", "?") for s in scenes)
        log(f"scène {sid} introuvable — scènes: {ids}")
        sys.exit(1)

    # --- voisins complets (Sxx-1 et Sxx+1 uniquement, pour maîtriser la taille) ---
    neighbor_scenes = {"previous": None, "next": None}
    if target_idx is not None and target_idx > 0:
        p = scenes[target_idx - 1]
        neighbor_scenes["previous"] = {
            "id": p.get("id"),
            "title": p.get("title"),
            "voiceover": _truncate((p.get("voiceover") or {}).get(lang_key, "")),
            "visualDescription": p.get("visualDescription", ""),
            "animationNotes": p.get("animationNotes", ""),
            "onScreenText": p.get("onScreenText", {}),
            "transitions": p.get("transitions", {}),
        }
    if target_idx is not None and target_idx < len(scenes) - 1:
        n = scenes[target_idx + 1]
        neighbor_scenes["next"] = {
            "id": n.get("id"),
            "title": n.get("title"),
            "voiceover": _truncate((n.get("voiceover") or {}).get(lang_key, "")),
            "visualDescription": n.get("visualDescription", ""),
            "animationNotes": n.get("animationNotes", ""),
            "onScreenText": n.get("onScreenText", {}),
            "transitions": n.get("transitions", {}),
        }

    # --- index global (1 ligne par scène) — rétrocompatibilité v3.6 ---
    neighbors = []
    for s in scenes:
        neighbors.append({
            "id": s["id"],
            "engine": s["engine"],
            "duration": s["duration"],
            "title": s.get("title", ""),
            "learning_objective": s.get("learning_objective", ""),
            "prerequisites": s.get("prerequisites", []),
            "incoming_context": s.get("incoming_context", ""),
            "outgoing_context": s.get("outgoing_context", ""),
        })

    # --- contextes entrant/sortant calculés par le Continuity Engine ---
    incoming_context = {}
    outgoing_context = {}
    if _CONTINUITY_AVAILABLE:
        dag = build_dag(scenes)
        # Bible visuelle optionnelle (C4) — indexée par id Vxx
        bible = {}
        bible_path = os.path.join(lesson_dir, "visual_continuity_bible.json")
        if os.path.exists(bible_path):
            try:
                bible_data = load_json(bible_path)
                for el in bible_data.get("elements", []) or []:
                    if el.get("id"):
                        bible[el["id"]] = el
            except Exception:
                bible = {}
        enriched = compute_scenes(scenes, lesson, dag, bible=bible)
        for entry in enriched:
            if entry["id"] == sid:
                incoming_context = entry.get("incoming_context", {})
                outgoing_context = entry.get("outgoing_context", {})
                break

    # --- définitions science de lesson.json (termes + faits utilisés) ---
    science_defs = _science_definitions(lesson, target)

    # --- budget timing ---
    budget = {
        "durationSeconds": target.get("duration", 0),
        "words": (target.get("voiceover") or {}).get("words", 0),
        "wpm": 0,
        "breathingSeconds": 0.0,
    }
    try:
        dur = float(target.get("duration", 0) or 0)
        wrd = int((target.get("voiceover") or {}).get("words", 0) or 0)
        if dur > 1.5 and wrd > 0:
            budget["wpm"] = round(wrd * 60 / (dur - 1.5), 1)
            budget["breathingSeconds"] = 0.5
    except (TypeError, ValueError):
        pass

    sb_hash = hashlib.sha256(
        json.dumps(sb, ensure_ascii=False, sort_keys=True).encode("utf-8")
    ).hexdigest()[:16]

    return {
        "scene": target,
        "neighborScenes": neighbor_scenes,
        "neighbors": neighbors,
        "incoming_context": incoming_context,
        "outgoing_context": outgoing_context,
        "scienceDefinitions": science_defs,
        "budget": budget,
        "voiceoverLanguage": lang_key,
        "storyboardHash": sb_hash,
    }


def main():
    ap = argparse.ArgumentParser(description="brief.json — mémoire compacte du projet (v3.6)")
    ap.add_argument("lesson_dir")
    ap.add_argument("--print", action="store_true", help="imprime le digest au lieu de l'écrire")
    ap.add_argument("--scene", default=None, help="imprime UNE scène compacte (ex: S06)")
    args = ap.parse_args()

    lesson_dir = args.lesson_dir if os.path.isabs(args.lesson_dir) else os.path.join(ROOT, args.lesson_dir)
    if not os.path.isdir(lesson_dir):
        log(f"dossier introuvable: {lesson_dir}")
        sys.exit(1)

    if args.scene:
        digest = scene_digest(lesson_dir, args.scene)
        print(json.dumps(digest, ensure_ascii=False, indent=1))
        return

    brief = build_brief(lesson_dir)
    # marquer stale si un brief existant pointe vers un autre hash
    out_path = os.path.join(lesson_dir, "brief.json")
    if os.path.exists(out_path):
        try:
            old = load_json(out_path)
            if old.get("storyboardHash") != brief.get("storyboardHash"):
                brief["stale"] = True
        except Exception:
            pass
    if args.print:
        print(json.dumps(brief, ensure_ascii=False, indent=1))
    else:
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(brief, f, ensure_ascii=False, indent=1)
        n = brief.get("totals", {}).get("scenes")
        log(f"écrit {os.path.relpath(out_path, ROOT)}"
            + (f" — {n} scènes" if n else " — pas encore de storyboard")
            + (" — STALE: régénéré depuis un storyboard modifié" if brief.get("stale") else ""))
        size = os.path.getsize(out_path)
        log(f"taille {size/1024:.1f}KB (remplace ~55KB de lectures directes)")


if __name__ == "__main__":
    main()
