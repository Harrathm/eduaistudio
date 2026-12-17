#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v3.9 — EDUAI Continuity Engine (noyau C1)
==============================================================
Moteur déterministe, même esprit que plan_brief.py : tout est calculé par
code, jamais par LLM.

Fonctions :
  1. Construit le graphe de dépendances (DAG) à partir de dependsOn.
  2. Vérifie acyclicité, tri topologique respecté, couverture des concepts
     déclarés dans lesson.json.
  3. Calcule incoming_context / outgoing_context par scène.
  4. Écrit output/<slug>/continuity.json.

Rétrocompatibilité (R3) : tous les champs sont optionnels. Si le storyboard
ne contient pas les nouveaux champs (learningObjective, concepts, dependsOn,
visualRefs, …), le moteur produit un continuity.json dégradé mais valide, et
le comportement actuel des agents reste inchangé.

Usage :
    python scripts/continuity_engine.py output/<slug>
    python scripts/continuity_engine.py output/<slug> --print
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from collections import defaultdict, deque
from datetime import date, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS_DIR = os.path.join(ROOT, "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)
from lang_utils import resolve_lang  # noqa: E402


def log(msg):
    print(f"continuity ▸ {msg}")


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")


def storyboard_hash(sb):
    return hashlib.sha256(
        json.dumps(sb, ensure_ascii=False, sort_keys=True).encode("utf-8")
    ).hexdigest()[:16]


# ---------------------------------------------------------------- DAG

def build_dag(scenes):
    """
    Construit le DAG à partir des champs dependsOn de chaque scène.
    Retourne un dict avec nodes, edges, acyclic, topologicalOrder.
    """
    scene_ids = [s.get("id") for s in scenes if s.get("id")]
    id_set = set(scene_ids)

    nodes = []
    edges = []
    adj = defaultdict(list)      # from -> [to]
    indeg = {sid: 0 for sid in scene_ids}
    depends = {sid: [] for sid in scene_ids}

    for s in scenes:
        sid = s.get("id")
        if not sid:
            continue
        prereqs = (s.get("prerequisites", []) or []) + (s.get("dependsOn", []) or [])
        depends[sid] = [p for p in prereqs if p in id_set]
        nodes.append({
            "id": sid,
            "dependsOn": depends[sid],
        })
        for p in depends[sid]:
            edges.append({"from": p, "to": sid, "label": "prerequisite"})
            adj[p].append(sid)
            indeg[sid] += 1

    # Acyclicité par algorithme de Kahn
    queue = deque([sid for sid in scene_ids if indeg[sid] == 0])
    topo = []
    while queue:
        # ordre déterministe : tri par ID
        queue = deque(sorted(queue))
        u = queue.popleft()
        topo.append(u)
        for v in sorted(adj[u]):
            indeg[v] -= 1
            if indeg[v] == 0:
                queue.append(v)

    acyclic = len(topo) == len(scene_ids)
    return {
        "nodes": nodes,
        "edges": edges,
        "acyclic": acyclic,
        "topologicalOrder": topo if acyclic else scene_ids,
    }


# ---------------------------------------------------------------- Contexte

def _ancestors(sid, adj_rev, cache=None):
    """Tous les ancêtres (directs et indirects) d'une scène dans le DAG."""
    if cache is None:
        cache = {}
    if sid in cache:
        return cache[sid]
    result = set()
    stack = list(adj_rev.get(sid, []))
    while stack:
        u = stack.pop()
        if u in result:
            continue
        result.add(u)
        stack.extend(adj_rev.get(u, []))
    cache[sid] = result
    return result


def _descendants(sid, adj, cache=None):
    """Tous les descendants d'une scène."""
    if cache is None:
        cache = {}
    if sid in cache:
        return cache[sid]
    result = set()
    stack = list(adj.get(sid, []))
    while stack:
        u = stack.pop()
        if u in result:
            continue
        result.add(u)
        stack.extend(adj.get(u, []))
    cache[sid] = result
    return result


def compute_scenes(scenes, lesson, dag, config=None, bible=None):
    """
    Calcule incoming_context / outgoing_context pour chaque scène.
    Retourne la liste enrichie.

    bible : dict optionnel indexé par id Vxx → {colorToken, colorValue, formStyle, position, proportions, movement, continuityConstraint}
            Si fourni, incoming_context inclut visualRefConventions pour les V-refs de la scène seulement (pas toute la bible).
    """
    scene_by_id = {s.get("id"): s for s in scenes if s.get("id")}
    scene_ids = [s.get("id") for s in scenes if s.get("id")]
    bible = bible or {}

    adj = defaultdict(list)      # from -> [to] (dépendants)
    adj_rev = defaultdict(list)  # to -> [from] (prérequis)
    for e in dag["edges"]:
        adj[e["from"]].append(e["to"])
        adj_rev[e["to"]].append(e["from"])

    anc_cache = {}
    desc_cache = {}

    # Index des faits et termes de lesson.json pour la science (P1)
    lesson_facts = {f.get("id"): f for f in (lesson or {}).get("facts", []) if f.get("id")}
    lesson_terms = {}
    for t in (lesson or {}).get("keyTerms", []) or []:
        ar = t.get("ar", "")
        if ar:
            lesson_terms[ar] = {
                "term": ar,
                "fr": t.get("fr", ""),
                "definition": t.get("definition", ""),
            }
    lesson_misconceptions = [
        m.get("wrong", "") for m in (lesson or {}).get("misconceptions", []) or []
    ]

    lang_key = resolve_lang({}) if False else None
    # On détermine la langue depuis le storyboard si disponible
    # (résolution simple, sans dépendance au config)

    enriched = []
    for i, s in enumerate(scenes):
        sid = s.get("id", f"S{i+1:02d}")
        if not sid:
            continue

        # --- incoming_context ---
        ancestors = _ancestors(sid, adj_rev, anc_cache)
        established_concepts = set()
        active_visual_refs = set()
        for aid in ancestors:
            asc = scene_by_id.get(aid, {})
            for c in (asc.get("scientific_concepts", []) or []) + (asc.get("concepts", []) or []):
                established_concepts.add(c)
            for vr in asc.get("visualRefs", []) or []:
                active_visual_refs.add(vr)

        # définitions science : termes et faits utilisés par cette scène
        onscreen_terms = (s.get("onScreenText", {}) or {}).get("terms", []) or []
        voice_terms = []
        vo = (s.get("voiceover") or {})
        for k in ("ar", "fr", "en"):
            if isinstance(vo.get(k), str):
                for term in lesson_terms:
                    if term in vo[k]:
                        voice_terms.append(term)

        science_defs = []
        seen_terms = set()
        for term in list(dict.fromkeys(onscreen_terms + voice_terms)):
            if term in lesson_terms and term not in seen_terms:
                science_defs.append(lesson_terms[term])
                seen_terms.add(term)

        facts_used = s.get("factsUsed", []) or []
        fact_defs = []
        for fid in facts_used:
            f = lesson_facts.get(fid)
            if f:
                stmt = f.get("statementAr") or f.get("statementFr") or f.get("statementEn", "")
                fact_defs.append({"term": fid, "fr": "", "definition": stmt})

        # merging : on garde les définitions de termes + faits
        science_defs = science_defs + fact_defs

        # transition de la scène précédente (lastTransition)
        last_transition = {}
        if i > 0:
            prev = scenes[i - 1]
            prev_trans = prev.get("transitions", {}) or {}
            last_transition = {
                "type": prev_trans.get("out", "fade"),
                "justification": prev_trans.get("out_justification", ""),
            }

        # question narrative ouverte : dérivée du narrativeRole de la scène précédente
        open_question = ""
        if i > 0:
            prev_role = scenes[i - 1].get("narrativeRole", "")
            if prev_role:
                open_question = f"Suite de : {prev_role}"

        budget = {
            "durationSeconds": s.get("duration", 0),
            "words": (s.get("voiceover") or {}).get("words", 0),
            "wpm": 0,
            "breathingSeconds": 0.0,
        }
        try:
            dur = float(s.get("duration", 0) or 0)
            wrd = int((s.get("voiceover") or {}).get("words", 0) or 0)
            if dur > 1.5 and wrd > 0:
                budget["wpm"] = round(wrd * 60 / (dur - 1.5), 1)
                budget["breathingSeconds"] = 0.5
        except (TypeError, ValueError):
            pass

        # conventions des V-refs de cette scène seulement (pas toute la bible)
        scene_vrefs = set(s.get("visualRefs", []) or [])
        visual_ref_conventions = []
        for vr in sorted(scene_vrefs):
            vr_entry = bible.get(vr, {})
            visual_ref_conventions.append({
                "id": vr,
                "colorToken": vr_entry.get("colorToken", ""),
                "colorValue": vr_entry.get("colorValue", ""),
                "formStyle": vr_entry.get("formStyle", ""),
                "position": vr_entry.get("position", ""),
                "proportions": vr_entry.get("proportions", ""),
                "movement": vr_entry.get("movement", ""),
                "continuityConstraint": vr_entry.get("continuityConstraint", ""),
            })

        incoming = {
            "establishedConcepts": sorted(established_concepts),
            "activeVisualRefs": sorted(active_visual_refs),
            "visualRefConventions": visual_ref_conventions,
            "openNarrativeQuestion": open_question,
            "lastTransition": last_transition,
            "scienceDefinitions": science_defs,
            "factsUsed": facts_used,
            "misconceptionsAddressed": s.get("addressesMisconceptions", []) or [],
            "budget": budget,
        }

        # --- outgoing_context ---
        descendants = _descendants(sid, adj, desc_cache)
        new_concepts = set((s.get("scientific_concepts", []) or []) + (s.get("concepts", []) or []))
        new_visual_refs = set(s.get("visualRefs", []) or [])
        # contraintes héritées + propres
        constraints = []
        for c in s.get("continuity_constraints", []) or []:
            constraints.append({
                "type": c.get("type", "scientific"),
                "description": c.get("description", ""),
                "enforced_by": c.get("enforced_by", "Continuity Engine"),
            })

        outgoing = {
            "newConcepts": sorted(new_concepts),
            "newVisualRefs": sorted(new_visual_refs),
            "preparesNextScene": (s.get("transitions", {}) or {}).get("prepares_next_scene", ""),
            "narrativeHook": s.get("title", ""),
            "continuityConstraints": constraints,
        }

        # --- voisins complets ---
        neighbors = {"previous": None, "next": None}
        if i > 0:
            p = scenes[i - 1]
            neighbors["previous"] = {
                "id": p.get("id"),
                "title": p.get("title"),
                "voiceover": (p.get("voiceover") or {}).get(lang_key or "ar", ""),
                "visualDescription": p.get("visualDescription", ""),
                "animationNotes": p.get("animationNotes", ""),
                "onScreenText": p.get("onScreenText", {}),
                "transitions": p.get("transitions", {}),
            }
        if i < len(scenes) - 1:
            n = scenes[i + 1]
            neighbors["next"] = {
                "id": n.get("id"),
                "title": n.get("title"),
                "voiceover": (n.get("voiceover") or {}).get(lang_key or "ar", ""),
                "visualDescription": n.get("visualDescription", ""),
                "animationNotes": n.get("animationNotes", ""),
                "onScreenText": n.get("onScreenText", {}),
                "transitions": n.get("transitions", {}),
            }

        enriched.append({
            "id": sid,
            "incoming_context": incoming,
            "outgoing_context": outgoing,
            "neighbors": neighbors,
        })

    return enriched


def compute_transitions(scenes):
    """Contrats de transition entre scènes consécutives (miroir in/out)."""
    contracts = []
    for i in range(len(scenes) - 1):
        cur = scenes[i]
        nxt = scenes[i + 1]
        cur_trans = cur.get("transitions", {}) or {}
        nxt_trans = nxt.get("transitions", {}) or {}
        out_type = cur_trans.get("out", "fade")
        in_type = nxt_trans.get("in", "fade")
        contracts.append({
            "from": cur.get("id"),
            "to": nxt.get("id"),
            "inType": in_type,
            "outType": out_type,
            "inJustification": nxt_trans.get("in_justification", ""),
            "outJustification": cur_trans.get("out_justification", ""),
            "mirrorOk": in_type == out_type,
        })
    return contracts


# ---------------------------------------------------------------- Couverture concepts

def compute_coverage(scenes, lesson):
    """Vérifie que tout concept de lesson.json est couvert par au moins une scène,
    et détecte les concepts déclarés dans les scènes mais absents de lesson.json."""
    lesson_concepts = [c.get("name", "") for c in (lesson or {}).get("concepts", []) or []]
    lesson_concept_set = set(lesson_concepts)
    scene_concepts = []
    for s in scenes:
        for c in (s.get("scientific_concepts", []) or []) + (s.get("concepts", []) or []):
            scene_concepts.append(c)
    covered = set(scene_concepts) & lesson_concept_set
    undeclared = sorted(set(scene_concepts) - lesson_concept_set)
    uncovered = [c for c in lesson_concepts if c not in covered]
    return {
        "totalConcepts": len(lesson_concepts),
        "coveredConcepts": len(covered),
        "uncoveredConcepts": uncovered,
        "sceneConceptsDeclared": scene_concepts,
        "sceneConceptsUndeclared": undeclared,
    }


# ---------------------------------------------------------------- Point d'entrée

def build_continuity(lesson_dir):
    sb_path = os.path.join(lesson_dir, "storyboard.json")
    if not os.path.exists(sb_path):
        log(f"storyboard.json introuvable dans {lesson_dir}")
        sys.exit(1)
    sb = load_json(sb_path)
    scenes = sb.get("scenes", []) or []

    lesson_path = os.path.join(lesson_dir, "lesson.json")
    lesson = load_json(lesson_path) if os.path.exists(lesson_path) else {}

    dag = build_dag(scenes)

    # Bible visuelle optionnelle (C4) — indexée par id Vxx
    bible_path = os.path.join(lesson_dir, "visual_continuity_bible.json")
    bible = {}
    if os.path.exists(bible_path):
        try:
            bible_data = load_json(bible_path)
            for el in bible_data.get("elements", []) or []:
                if el.get("id"):
                    bible[el["id"]] = el
        except Exception:
            bible = {}

    scenes_ctx = compute_scenes(scenes, lesson, dag, bible=bible)
    transitions = compute_transitions(scenes)
    coverage = compute_coverage(scenes, lesson)

    continuity = {
        "$schema": "schemas/continuity.schema.json",
        "kind": "eduai-continuity",
        "version": 1,
        "slug": sb.get("slug", os.path.basename(os.path.normpath(lesson_dir))),
        "generatedAt": date.today().isoformat() + "T00:00:00",
        "sourceStoryboardHash": storyboard_hash(sb),
        "sceneCount": len(scenes),
        "dag": dag,
        "scenes": scenes_ctx,
        "transitions": transitions,
        "coverage": coverage,
    }
    if bible:
        continuity["bible"] = {
            "elementCount": len(bible),
            "elementIds": sorted(bible.keys()),
        }
    return continuity


def main():
    ap = argparse.ArgumentParser(description="EDUAI Continuity Engine — génère continuity.json")
    ap.add_argument("path", help="Dossier du projet (ex: output/fonction-reproductrice-homme) "
         "OU fichier storyboard.json (compatibilité appel externe)")
    ap.add_argument("--print", action="store_true", help="Affiche le JSON au lieu de l'écrire")
    args = ap.parse_args()

    raw = args.path if os.path.isabs(args.path) else os.path.join(ROOT, args.path)

    # Accepte un fichier storyboard.json : on en déduit le dossier parent
    if os.path.isfile(raw):
        lesson_dir = os.path.dirname(os.path.abspath(raw))
    elif os.path.isdir(raw):
        lesson_dir = raw
    else:
        log(f"introuvable: {raw}")
        sys.exit(1)

    continuity = build_continuity(lesson_dir)

    if not continuity["dag"]["acyclic"]:
        log("ATTENTION: le graphe de dépendances contient un cycle — voir dag.acyclic = false")

    if args.print:
        print(json.dumps(continuity, ensure_ascii=False, indent=1))
        return

    out_path = os.path.join(lesson_dir, "continuity.json")
    save_json(out_path, continuity)
    size = os.path.getsize(out_path)
    log(f"écrit {os.path.relpath(out_path, ROOT)} — {size/1024:.1f} KB, {continuity['sceneCount']} scènes")
    log(f"DAG acyclique: {continuity['dag']['acyclic']} | concepts couverts: {continuity['coverage']['coveredConcepts']}/{continuity['coverage']['totalConcepts']}")


if __name__ == "__main__":
    main()
