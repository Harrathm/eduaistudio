# Documentation des 9 livrables — EDUAI Motion Studio v3.9

> Ce document décrit les 9 documents produits pour chaque projet vidéo selon le
> nouveau workflow unifié en 14 étapes (pipelines/00-workflow-14-etapes.md).
> Les modèles (templates) se trouvent dans `templates/livrables/`.

## Liste des livrables

| # | Livrable | Fichier | Producteur | Étape workflow |
|---|----------|---------|------------|----------------|
| 1 | Curriculum Blueprint | `curriculum_blueprint.md` | Curriculum Analyst | 1-3 |
| 2 | Scientific Knowledge Base | `scientific_knowledge_base.md` | Scientific Expert | 2 |
| 3 | Pedagogical Blueprint | `pedagogical_blueprint.md` | Pedagogical Designer | 4-5 |
| 4 | Narrative Architecture | `narrative_architecture.md` | Narrative Architect | 6 |
| 5 | Educational Script | `educational_script.md` | Scriptwriter | 7 |
| 6 | Storyboard (étendu) | `storyboard.json` | Narrative + Scriptwriter | 9 |
| 7 | Visual Continuity Bible | `visual_continuity_bible.md` | Visual Continuity Director | 11 |
| 8 | Scene Instructions | `scene_instructions.json` | Visual Continuity Director | 11 |
| 9 | Quality Assurance Report | `quality_assurance_report.md` | Scientific Pedagogical QC | 14 |

---

## 1. Curriculum Blueprint — `curriculum_blueprint.md`

**Objectif** : Définir le cadre pédagogique du cours (niveau, programme, objectifs, prérequis, alignement).

**Contenu** :
- Informations générales (titre, slug, niveau, matière, thème, pages du manuel, durée cible, langue)
- Objectifs pédagogiques (formulés de manière comportementale)
- Compétences à développer
- Prérequis identifiés
- Notions essentielles vs secondaires (avec référence manuel)
- Alignement avec le programme officiel tunisien
- Documents sources exploités
- Décisions du Curriculum Analyst

**Modèle** : `templates/livrables/01-curriculum_blueprint.md.template`

---

## 2. Scientific Knowledge Base — `scientific_knowledge_base.md`

**Objectif** : Garantir l'exactitude scientifique avec traçabilité source pour chaque affirmation.

**Contenu** :
- Faits scientifiques validés (ID, valeur, unité, formulation, source, confiance)
- Relations de cause à effet
- Terminologie validée (terme AR/FR, définition, première apparition scène)
- Contradictions potentielles détectées et résolutions
- Distinction connaissance établie / hypothèse / modèle
- Décisions du Scientific Expert

**Règle** : Aucune affirmation scientifique sans source identifiable.

**Modèle** : `templates/livrables/02-scientific_knowledge_base.md.template`

---

## 3. Pedagogical Blueprint — `pedagogical_blueprint.md`

**Objectif** : Transformer les connaissances en parcours d'apprentissage progressif avec problématique centrale.

**Contenu** :
- Problématique centrale (une question qui guide toute la vidéo)
- Démarche scientifique appliquée (Observation → Problématique → Investigation → Résultats → Interprétation → Conclusion, adaptée au sujet)
- Parcours d'apprentissage : étapes successives (objectif, situation pédagogique, question, observation, interprétation, conclusion)
- Progression du simple au complexe
- Questions scientifiques par scène
- Décisions du Pedagogical Designer

**Modèle** : `templates/livrables/03-pedagogical_blueprint.md.template`

---

## 4. Narrative Architecture — `narrative_architecture.md`

**Objectif** : Transformer le contenu en histoire audiovisuelle cohérente (fil conducteur).

**Contenu** :
- Fil conducteur (en une phrase)
- Structure narrative (introduction, développement, conclusion)
- Rôle de chaque scène avec réponse aux 3 questions :
  1. Pourquoi cette scène apparaît-elle maintenant ?
  2. Quel lien avec la scène précédente ?
  3. Quelle information prépare-t-elle pour la scène suivante ?
- Transitions entre scènes (type + justification narrative + élément visuel conservé)
- Question centrale et sa résolution
- Décisions du Narrative Architect

**Modèle** : `templates/livrables/04-narrative_architecture.md.template`

---

## 5. Educational Script — `educational_script.md`

**Objectif** : Rédiger la narration orale scène par scène avec synchronisation visuelle.

**Contenu** :
- Règles de rédaction (langue unique, ≤15 mots/phrase, terme français entre parenthèses, pas de « et maintenant »)
- Script scène par scène (narration, notions, message essentiel, lien précédent, transition suivante, indications visuelles, durée, mots)
- Budget global de mots et de durée
- Décisions du Scriptwriter

**Règles** :
- Langue unique par vidéo (décidée une fois, pas de mélange ar/fr/en)
- Terme français entre parenthèses au premier ressort en arabe
- ≤ 12 mots par élément texte à l'écran

**Modèle** : `templates/livrables/05-educational_script.md.template`

---

## 6. Storyboard étendu — `storyboard.json`

**Objectif** : Plan de production exécutoire avec champs de continuité.

**Nouveaux champs v3.9 (ajoutés au schéma existant)** :
- `learning_objective` : objectif d'apprentissage précis
- `scientific_concepts` : concepts mobilisés (liés à lesson.json)
- `prerequisites` : IDs des scènes précédentes (graphe de dépendances)
- `incoming_context` : contexte reçu de la scène précédente
- `outgoing_context` : contexte transmis à la scène suivante
- `continuity_constraints` : contraintes (scientific/pedagogical/narrative/visual/temporal)
- `transitions.in_justification` / `transitions.out_justification` : justification narrative
- `transitions.prepares_next_scene` : information préparée pour la suite
- `transitions.visual_continuity_in/out` : élément visuel conservé

**Schéma** : `schemas/storyboard.schema.json`

**Modèle** : `templates/livrables/06-storyboard.json.template`

---

## 7. Visual Continuity Bible — `visual_continuity_bible.md`

**Objectif** : Construire une mémoire visuelle commune à toutes les scènes.

**Contenu** :
- Palette de couleurs (charte 2026 uniquement : navy #0D1B2A + orange #FF6B2B + crème)
- Conventions graphiques (nœud, flèche, leader line, pastille, badge)
- Représentations biologiques standardisées par élément
- Règles de mouvement (easing, stagger, zoom max, cadence)
- Éléments récurrents par scène (provenance et évolution)
- Transitions graphiques entre scènes consécutives
- Décisions du Visual Continuity Director

**Règles charte 2026** : aucune couleur hors charte, un seul accent Orange 100 par écran, fond navy à plat, texte ≥ 4.5:1 contraste.

**Modèle** : `templates/livrables/07-visual_continuity_bible.md.template`

---

## 8. Scene Instructions — `scene_instructions.json`

**Objectif** : Pont structuré entre le storyboard (quoi) et le build (comment). Chaque scène partage le même `scene_id` avec storyboard.json.

**Champs** :
- `scene_id`, `lesson_slug`, `learning_objective`
- `scientific_concepts`, `prerequisites`, `incoming_context`, `outgoing_context`
- `narration` (text, essential_message, language, word_count, estimated_duration)
- `visual_elements` (element_id, type, role, visual_identity, continuity)
- `animation_instructions` (engine_specific, sync_with_voiceover, motion_primitive)
- `transition_in` / `transition_out` (type, justification, duration, visual_continuity)
- `duration`, `continuity_constraints`, `engine`, `voiceover_sync`
- `review_status`, `source_facts` (traçabilité vers lesson.json facts)

**Schéma** : `schemas/scene_instructions.schema.json`

**Règle** : Aucune information scientifique dans une animation sans correspondance dans `scientific_knowledge_base.md` ou `lesson.json → facts`.

**Modèle** : `templates/livrables/08-scene_instructions.json.template`

---

## 9. Quality Assurance Report — `quality_assurance_report.md`

**Objectif** : Contrôle qualité final avant production vidéo (agent indépendant des générateurs).

**Contenu** :
- Décision finale (« مقبول » / « يحتاج تعديلات »)
- Scoring qualité sur 100 points :
  - Exactitude scientifique : 25 pts
  - Cohérence pédagogique : 20 pts
  - Continuité narrative : 20 pts
  - Correspondance narration/animation : 15 pts
  - Continuité visuelle : 10 pts
  - Rythme audiovisuel : 10 pts
- Seuils : 90-100 = validation · 80-89 = conditionnel · <80 = révision
- Règle de rejet impératif : erreur scientifique majeure ou contradiction pédagogique fondamentale = rejet quel que soit le score
- Tableau des observations par scène (élément, gravité, description, correction)
- Statistiques (scènes inspectées, faits traçés, transitions justifiées, erreurs bloquantes)
- Note pour le maître d'ouvrage (3 points à vérifier)

**Modèle** : `templates/livrables/09-quality_assurance_report.md.template`

---

## Schémas JSON

| Schéma | Fichier | Rôle |
|--------|---------|------|
| Storyboard | `schemas/storyboard.schema.json` | Plan de production avec champs de continuité |
| Scene Instructions | `schemas/scene_instructions.schema.json` | Instructions d'animation par scène |
| Lesson | `schemas/lesson.schema.json` | Structure des connaissances (faits, concepts, objectifs) |
| Scene | `schemas/scene.schema.json` | Données de build par scène (technique) |
| Brief | `schemas/brief.schema.json` | Mémoire de projet partagé avec les agents |

---

## Exemple de projet complet : `output/la-structure-du-sol/`

Un exemple complet de tous les 9 livrables est disponible dans le dossier `output/la-structure-du-sol/` (sujet SVT 7ème année : la structure du sol).

Tous les fichiers JSON passent la validation `scripts/validate.py` et le `scripts/continuity_engine.py`.
