# Pipeline 00 — workflow unifié des 14 étapes (EDUAI Motion Studio v3.9)

> ce pipeline remplace et complète les pipelines 01–11 existants. Il impose la validation
> scientifique, pédagogique et narrative avant tout rendu vidéo.

## Vue d'ensemble

```
ÉTAPE 1  Analyse documents sources          → Curriculum Analyst       → sources structurées
ÉTAPE 2  Extraction connaissances           → Scientific Expert        → scientific_knowledge_base.md
ÉTAPE 3  Conformité programme               → Curriculum Analyst       → alignement programme tunisien
ÉTAPE 4  Plan pédagogique                   → Pedagogical Designer     → pedagogical_blueprint.md
ÉTAPE 5  Problématique centrale             → Pedagogical Designer     → problématique formulée
ÉTAPE 6  Architecture narrative             → Narrative Architect      → narrative_architecture.md
ÉTAPE 7  Script complet                     → Scriptwriter             → educational_script.md
ÉTAPE 8  Vérification script                → Scientific Pedagogical QC|→ rapport étape 8 (rejet si erreur majeure)
ÉTAPE 9  Storyboard                         → Narrative + Scriptwriter |→ storyboard.json étendu
ÉTAPE 10 Continuité scènes                  → Continuity Engine        → continuity_graph.json
ÉTAPE 11 Instructions animation             → Visual Continuity Dir.   → scene_instructions.json
ÉTAPE 12 Correspondance nar/anim            → Scientific Pedagogical QC|→ rapport étape 12
ÉTAPE 13 Génération/assemblage              → Moteurs + Render Engineer|→ scènes + merged.mp4
ÉTAPE 14 QC final                           → Scientific Pedagogical QC|→ quality_assurance_report.md
```

## Règle impérative

**Aucun rendu vidéo (étape 13) n'est lancé avant que les étapes 3, 5, 6, 8, 10, 12 ne soient terminées et validées.**

## Détails par étape

### ÉTAPE 1 — Analyse des documents sources
- **Agent** : Curriculum Analyst
- **Entrée** : texte, PDF, ou sujet fourni par l'utilisateur
- **Sortie** : sources identifiées, pages du manuel repérées
- **Livrable** : partie de `curriculum_blueprint.md` (sources)

### ÉTAPE 2 — Extraction et structuration des connaissances scientifiques
- **Agent** : Scientific Expert
- **Entrée** : `curriculum_blueprint.md`, documents sources
- **Sortie** : faits validés, relations cause-effet, terminologie
- **Livrable** : `scientific_knowledge_base.md`
- **Porte** : chaque affirmation a une source identifiable

### ÉTAPE 3 — Vérification de conformité au programme
- **Agent** : Curriculum Analyst
- **Entrée** : `scientific_knowledge_base.md`, programme tunisien 4ème SE
- **Sortie** : alignement validé, écarts signalés
- **Porte** : notions essentielles couvertes, prérequis identifiés

### ÉTAPE 4 — Construction du plan pédagogique
- **Agent** : Pedagogical Designer
- **Entrée** : `scientific_knowledge_base.md`, `curriculum_blueprint.md`
- **Sortie** : étapes successives, situations pédagogiques
- **Livrable** : `pedagogical_blueprint.md`

### ÉTAPE 5 — Définition de la problématique centrale
- **Agent** : Pedagogical Designer
- **Entrée** : `pedagogical_blueprint.md`
- **Sortie** : une question centrale qui guide toute la vidéo
- **Porte** : la problématique est maintenue jusqu'à sa résolution

### ÉTAPE 6 — Construction de l'architecture narrative
- **Agent** : Narrative Architect
- **Entrée** : `pedagogical_blueprint.md`, `scientific_knowledge_base.md`
- **Sortie** : fil conducteur, rôle de chaque scène, transitions
- **Livrable** : `narrative_architecture.md`

### ÉTAPE 7 — Rédaction du script complet
- **Agent** : Scriptwriter
- **Entrée** : `narrative_architecture.md`, `scientific_knowledge_base.md`
- **Sortie** : narration scène par scène, message essentiel, indications visuelles
- **Livrable** : `educational_script.md`

### ÉTAPE 8 — Vérification scientifique et pédagogique du script
- **Agent** : Scientific Pedagogical QC (indépendant des générateurs)
- **Entrée** : `educational_script.md`, `scientific_knowledge_base.md`
- **Sortie** : rapport de vérification
- **Porte** : rejet automatique si erreur scientifique majeure ou contradiction pédagogique fondamentale

### ÉTAPE 9 — Construction du storyboard
- **Agents** : Narrative Architect + Scriptwriter
- **Entrée** : `educational_script.md`, `narrative_architecture.md`
- **Sortie** : `storyboard.json` étendu avec champs de continuité
- **Commande** : `/storyboard <slug>`
- **Porte** : `validate.py` OK + appel `continuity_engine.py`

### ÉTAPE 10 — Vérification de continuité entre scènes
- **Outil** : EDUAI Continuity Engine (`scripts/continuity_engine.py`)
- **Entrée** : `storyboard.json`
- **Sortie** : `continuity_graph.json`, `continuity_report.md`
- **Porte** : graphe acyclique, contexte cohérent, faits traçables, transitions justifiées

### ÉTAPE 11 — Génération des instructions d'animation
- **Agent** : Visual Continuity Director
- **Entrée** : `storyboard.json`, `visual_continuity_bible.md`
- **Sortie** : `scene_instructions.json` (schéma structuré)
- **Porte** : chaque élément visuel a une identité, correspondance narration/visuel

### ÉTAPE 12 — Vérification correspondance narration/animation
- **Agent** : Scientific Pedagogical QC
- **Entrée** : `scene_instructions.json`, `educational_script.md`, `voice.json`
- **Sortie** : rapport de correspondance
- **Porte** : chaque mot prononcé correspond à un événement visuel

### ÉTAPE 13 — Génération et assemblage vidéo
- **Agents** : motion-designer / manim-animator / blender-artist + render-engineer
- **Entrée** : `scene_instructions.json`, `storyboard.json`
- **Sortie** : scènes rendues, `merged.mp4`
- **Commande** : `/build-video <slug>` puis `/render`
- **Porte** : ffprobe Δ ≤ 2 s vs storyboard.totalDuration

### ÉTAPE 14 — Contrôle qualité du rendu final
- **Agent** : Scientific Pedagogical QC
- **Entrée** : `merged.mp4`, tous les livrables précédents
- **Sortie** : `quality_assurance_report.md` (scoring 100 pts)
- **Porte** : décision « مقبول » ou « يحتاج تعديلات »

## Commandes associées

| Commande | Étape | Agent |
|----------|-------|-------|
| `/analyze <slug>` | 1 | svt-editor (Curriculum Analyst) |
| `/storyboard <slug>` | 9 | storyboard-architect |
| `/continuity <slug>` | 10 | director (Continuity Engine) |
| `/build-video <slug>` | 13 | director (moteurs d'exécution) |
| `/review <slug>` | 14 | scientific-reviewer |

## Livrables finaux par projet

1. `curriculum_blueprint.md`
2. `scientific_knowledge_base.md`
3. `pedagogical_blueprint.md`
4. `narrative_architecture.md`
5. `educational_script.md`
6. `storyboard.json` (étendu)
7. `visual_continuity_bible.md`
8. `scene_instructions.json`
9. `quality_assurance_report.md`

## Compatibilité

- Les fichiers existants (`lesson.json`, `storyboard.json`, `scene.json`, `voice.json`, `brief.json`) sont conservés et étendus.
- Les outils déterministes (`validate.py`, `plan_brief.py`, `concat.py`, `generate.py`) sont conservés et étendus.
- Les portes humaines (approbation storyboard, décision QC, échantillon voix) sont conservées.
