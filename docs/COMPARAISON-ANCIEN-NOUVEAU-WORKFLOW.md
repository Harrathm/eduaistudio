# Comparaison : ancien workflow vs nouveau workflow v3.9

> Cette synthèse compare le workflow historique d'EDUAI Motion Studio avec le nouveau
> workflow unifié en 14 étapes, sur deux sujets de test : `evolution-biologique` (4ème SE)
> et `la-structure-du-sol` (7ème année).

---

## 1. Principaux problèmes de l'ancien workflow (diagnostic Phase A)

| Problème | Conséquence |
|----------|-------------|
| Pas de base de connaissances structurée | Faits utilisés sans traçabilité source |
| Un seul agent écrit tout le scénario | Contradictions non détectées |
| Pas de vérification script ↔ animation | Décalage entre narration et visuel |
| Scènes générées isolément | Pas de contexte entrant/sortant |
| Transitions `fade/fade` systématiques | Pas de justification narrative |
| Pas de « Bible de continuité visuelle » | Changements de style injustifiés |
| Pas de problématique centrale formalisée | Scènes indépendantes assemblées |

---

## 2. Nouveaux livrables (v3.9)

| # | Livrable | Ancien workflow | Nouveau workflow |
|---|----------|-----------------|------------------|
| 1 | Curriculum Blueprint | ❌ Absent | ✅ Curriculum Analyst |
| 2 | Scientific Knowledge Base | ❌ Absent | ✅ Scientific Expert |
| 3 | Pedagogical Blueprint | ❌ Absent | ✅ Pedagogical Designer |
| 4 | Narrative Architecture | ❌ Absent | ✅ Narrative Architect |
| 5 | Educational Script | ⚠️ voiceover.md seulement | ✅ Scriptwriter |
| 6 | Storyboard (étendu) | ✅ storyboard.json | ✅ storyboard.json + champs continuité |
| 7 | Visual Continuity Bible | ❌ Absent | ✅ Visual Continuity Director |
| 8 | Scene Instructions | ❌ Absent | ✅ scene_instructions.json |
| 9 | Quality Assurance Report | ⚠️ review-report.md | ✅ quality_assurance_report.md (scoring 100 pts) |

---

## 3. Nouveaux agents spécialisés (v3.9)

L'architecture existante (12 agents) a été **redistribuée**, pas dupliquée :

| Agent | Type | Nouveau livrable | Ancien équivalent |
|-------|------|------------------|-------------------|
| Curriculum Analyst | Nouveau | curriculum_blueprint.md | svt-editor (partiellement) |
| Scientific Expert | Nouveau | scientific_knowledge_base.md | svt-editor (partiellement) |
| Pedagogical Designer | Nouveau | pedagogical_blueprint.md | — |
| Narrative Architect | Nouveau | narrative_architecture.md | storyboard-architect (partiellement) |
| Scriptwriter | Nouveau | educational_script.md | storyboard-architect (partiellement) |
| Visual Continuity Director | Nouveau | visual_continuity_bible.md | — |
| Scientific Pedagogical QC | Renforcé | quality_assurance_report.md | scientific-reviewer (renforcé) |

Les agents d'exécution (motion-designer, manim-animator, blender-artist, voice-engineer,
render-engineer, mastering-engineer, social-exporter) conservent leurs rôles.

---

## 4. Nouveaux outils et schémas

| Outil / Schéma | Fichier | Rôle |
|----------------|---------|------|
| Continuity Engine | `scripts/continuity_engine.py` | Graphe de dépendances, détection cycles, cohérence contexte, traçabilité faits |
| Schéma Scene Instructions | `schemas/scene_instructions.schema.json` | Instructions d'animation structurées |
| Tests automatisés | `scripts/test_continuity.py` | Vérification schémas, dépendances, durée, traçabilité |
| Pipeline 14 étapes | `pipelines/00-workflow-14-etapes.md` | Workflow unifié avec portes de validation |
| Documentation livrables | `docs/LIVRABLES-EDUAI-V3.9.md` | Documentation des 9 livrables |

---

## 5. Comparaison sur les deux sujets de test

### 5.1 `evolution-biologique` (4ème SE, 19 scènes, format brand-standard)

| Critère | Ancien workflow | Nouveau workflow |
|---------|-----------------|------------------|
| Traçabilité des faits | ❌ Pas de vérification | ✅ 15/15 faits traçables |
| Continuité inter-scènes | ❌ Scènes isolées | ✅ Graphe acyclique, pas de cycle |
| Contexte entrant/sortant | ❌ Absent | ⚠️ Non renseigné (contenu existant) |
| Justification des transitions | ❌ fade/fade systématique | ⚠️ 16 avertissements fade/fade |
| Problématique centrale | ❌ Implicite | ❌ Non formalisé (contenu existant) |
| Scoring qualité | ❌ Absent | ❌ Non appliqué (contenu existant) |

**Observation** : `evolution-biologique` a été produit avec l'ancien workflow. Les avertissements de continuité (16 fade/fade sans justification) montrent exactement les problèmes que le nouveau workflow cherche à éliminer.

### 5.2 `la-structure-du-sol` (7ème année, 13 scènes, format brand-standard)

| Critère | Ancien workflow | Nouveau workflow |
|---------|-----------------|------------------|
| Traçabilité des faits | ❌ N/A | ✅ 12/12 faits traçables (100%) |
| Continuité inter-scènes | ❌ N/A | ✅ Graphe acyclique, pas de cycle |
| Contexte entrant/sortant | ❌ N/A | ✅ 12/12 scènes avec incoming_context |
| Justification des transitions | ❌ N/A | ✅ Toutes justifiées (0 avertissement) |
| Problématique centrale | ❌ N/A | ✅ « De quoi est fait le sol ? » |
| Scoring qualité | ❌ N/A | ✅ 94/100 — Validation |

**Observation** : `la-structure-du-sol` a été produit intégralement selon le nouveau workflow v3.9. Tous les tests passent, zéro erreur, zéro avertissement de continuité.

---

## 6. Améliorations mesurables

| Indicateur | Ancien workflow | Nouveau workflow | Amélioration |
|------------|-----------------|------------------|--------------|
| Faits sans source | Non mesuré | 0 (règle impérative) | ✅ Élimination |
| Scènes sans contexte | Non mesuré | 0 (règle impérative) | ✅ Élimination |
| Transitions sans justification | Système (fade/fade) | 0 sur nouveau contenu | ✅ Élimination |
| Erreurs scientifiques non détectées | Possible | Rejet impératif | ✅ Garantie |
| Problématique centrale | Absente | Obligatoire | ✅ Ajout |
| Mémoire visuelle partagée | Absente | Visual Continuity Bible | ✅ Ajout |
| Scoring qualité structuré | Absent | 100 points avec seuils | ✅ Ajout |

---

## 7. Compatibilité descendante

Tous les fichiers existants sont conservés et étendus (pas de suppression) :
- `lesson.json`, `storyboard.json`, `scene.json`, `voice.json`, `brief.json`
- `validate.py`, `plan_brief.py`, `concat.py`, `generate.py`
- Moteurs Remotion / Manim / Blender
- Portes humaines (approbation storyboard, décision QC, échantillon voix)
- Charte 2026 (navy #0D1B2A + orange #FF6B2B)
- Modèle unique opencode/nemotron-3.5-super-vl-free

L'ancien contenu (`evolution-biologique`) reste valide : `validate.py` retourne PASS (0 échec), avec des avertissements de continuité qui indiquent où enrichir le contenu lors d'une future migration.

---

## 8. Conclusion

Le nouveau workflow v3.9 transforme EDUAI Motion Studio d'un simple assembleur de scènes indépendantes en un système intelligent de conception pédagogique où :
- Chaque scène a une fonction pédagogique précise (learning_objective)
- Chaque explication découle naturellement de la précédente (incoming_context)
- Chaque illustration sert une idée scientifique (scientific_concepts + source_facts)
- Chaque animation correspond exactement à la narration (voiceover_sync)
- Chaque transition aide l'élève à comprendre (transitions.in_justification / out_justification)
- Toute la vidéo répond à une problématique centrale (Pedagogical Blueprint)
- La conclusion découle logiquement des observations (Narrative Architecture)
