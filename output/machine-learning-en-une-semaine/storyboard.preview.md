# Aperçu du storyboard — Apprendre le Machine Learning en une semaine

Leçon : `machine-learning-en-une-semaine` | Langue : français (fr) | LTR | 1920×1080 @ 30 fps

## Indicateur temps réel

| Indicateur | Valeur |
|---|---|
| Nombre de scènes | 15 (S01 → S15) |
| Durée totale | 428,5 s (~7 min 08 s) — dans la cible [390, 450] |
| Nombre de mots (commentaire) | 1 016 — dans la cible [900, 1 154] @ 150 wpm (fr) |
| Langue du commentaire / texte écran | français (`voiceover.fr` / `onScreenText.fr`) uniquement |
| Direction | LTR, alignement gauche/centré, flèches de séquence vers la droite |
| Fiche validée | `scripts/validate.py` → **0 échec, 0 avertissement** |

## Répartition des moteurs

| Moteur | Nombre de scènes | Scènes |
|---|---|---|
| Remotion | 14 | S01, S02, S03, S04, S05, S07, S08, S09, S10, S11, S12, S13, S14, S15 |
| Manim | 1 | S06 — La descente de gradient (seule scène Manim, 30,0 s, dans [15, 30]) |
| Blender | 0 | — (leçon conceptuelle : aucun modèle 3D, coût non justifié) |

## Les 7 chapitres (C1 → C7)

Tous de domaine `data-science`, dans l'ordre des `sections` de `lesson.json`.

| Chapitre | Titre |
|---|---|
| C1 | Jour 1 — Les fondations du machine learning |
| C2 | Jour 2 — La régression |
| C3 | Jour 3 — La classification |
| C4 | Jour 4 — Le clustering |
| C5 | Jour 5 — La détection d'anomalies |
| C6 | Jour 6 — L'apprentissage par renforcement |
| C7 | Jour 7 — Deep learning et IA générative |

## Tableau des scènes (ordre chronologique, `start` chaîné sans trou)

| ID | Titre | Moteur | Durée | Début | Composant principal |
|---|---|---|---|---|---|
| S01 | Hook — Apprendre le ML en une semaine (intro) | Remotion | 10,0 s | 0 s | AnimatedTitle + CounterStat |
| S02 | Objectifs de la semaine (objectives) | Remotion | 16,5 s | 10 s | CalloutBadge ×3 |
| S03 | Jour 1 — Qu'est-ce que le machine learning ? (concept) | Remotion | 36,0 s | 26,5 s | AnimatedTitle + LowerThird + SmartArrow |
| S04 | Jour 1 — Les trois branches (concept) | Remotion | 36,5 s | 62,5 s | CalloutBadge ×3 |
| S05 | Jour 2 — Régression linéaire f(x) = wx + b (concept) | Remotion | 33,0 s | 99 s | FormulaCard + DiagramLabel |
| S06 | Jour 2 — La descente de gradient (process) | Manim | 30,0 s | 132 s | Manim `templates/process_scene.py` |
| S07 | Jour 3 — Classification et le plus proche voisin (concept) | Remotion | 35,0 s | 162 s | ComparisonSplit + SmartArrow |
| S08 | Jour 4 — Clustering K-Means et méthode du coude (concept) | Remotion | 34,0 s | 197 s | BarChart + SmartArrow |
| S09 | Jour 5 — Détection d'anomalies (LOF) (concept) | Remotion | 35,5 s | 231 s | CalloutBadge |
| S10 | Jour 6 — Apprentissage par renforcement (Q-learning) (concept) | Remotion | 39,0 s | 266,5 s | SmartArrow + CounterStat |
| S11 | Jour 7 — Deep learning et réseaux de neurones (concept) | Remotion | 29,5 s | 305,5 s | CalloutBadge |
| S12 | Jour 7 — LLM et IA générative (concept) | Remotion | 30,5 s | 335 s | LowerThird + CounterStat |
| S13 | Quiz récapitulatif (quiz) | Remotion | 14,5 s | 365,5 s | QuizCard |
| S14 | Résumé — les 7 jours en une carte (summary) | Remotion | 36,5 s | 380 s | SummaryMap |
| S15 | Conclusion et appel à l'action (outro) | Remotion | 12,0 s | 416,5 s | EndCard |

## Carte de validation des règles

- Hook (S01) : 10,0 s ∈ [8, 12] ✅ — ouvre par une question : *« Et si vous pouviez maîtriser le machine learning en sept jours ? »
- Résumé avant la conclusion (S14) ✅
- Outro (S15) : 12,0 s ∈ [8, 12] ✅
- Chaque scène ∈ [4, 45] s ✅
- `start` de chaque scène = fin de la précédente (chaîne connectée) ✅
- `totalDuration` = somme exacte des durées (428,5 s) ✅
- `voiceoverWordsTotal` = somme des mots par scène (1 016) ✅
- Texte écran ≤ 12 mots par élément ✅
- Tous les nombres cités proviennent de `lesson.json.facts` (7, 1959, 150 000, 3, f(x)=wx+b, Loss, η=1, k=3, K=4, novembre 2022, 2017, 1000 épisodes/pas, γ=0,99, α=0,1, 1 000 000 vues) ✅
- Un seul moteur par scène ; aucun mélange Remotion/Manim/Blender ✅

## Accroche d'ouverture (Hook)

> « Et si vous pouviez maîtriser le machine learning en sept jours ? Sept chapitres, un par jour, et tout commence maintenant. » (S01)
