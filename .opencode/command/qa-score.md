# Commande — /qa-score

## Objet
Calcule le score qualité sur 100 points (part déterministe par code) et applique la
règle de veto si nécessaire. Produit `output/<slug>/quality_assurance_report.json`.

## Syntaxe
```
/qa-score <slug>
```

## Déroulement

1. **Lecture des artefacts** : `lesson.json`, `storyboard.json`,
   `continuity.json`, `visual_continuity_bible.json`, `brief.json`
2. **Calcul déterministe** par `scripts/quality_score.py` :
   - Exactitude scientifique (25 pts) : traçabilité faits/termes, couverture objectifs
   - Cohérence pédagogique (20 pts) : couverture objectifs + DAG
   - Continuité narrative (20 pts) : DAG acyclique + transitions miroir
   - Correspondance narration/animation (15 pts) : durée/mots/respiration
   - Continuité visuelle (10 pts) : cohérence V-refs vs bible
   - Rythme audiovisuel (10 pts) : durée/mots/respiration
3. **Règle de veto** : si `--veto` est passé, le statut devient `rejected`
   quel que soit le score.
4. **Écriture** du rapport `quality_assurance_report.json`

## Syntaxe complète
```
/qa-score <slug> [--veto --veto-reason "raison" --veto-scene Sxx --veto-fact Fxx --reviewer "nom"]
```

## Rétrocompatibilité (R3)
Si le projet n'a pas de `visual_continuity_bible.json` ni de `continuity.json`,
le scoring fonctionne quand même (champs optionnels). Le comportement actuel est
inchangé.

## Portes
- Avant : `lesson.json` et `storyboard.json` doivent être valides (`validate.py --all`)
- Après : `quality_assurance_report.json` est valide contre
  `schemas/quality_report.schema.json`

## Important
Le score n'est JAMAIS une preuve automatique de qualité. Le reviewer doit saisir
la part qualitative (justification + références de scènes) dans le rapport final.
Le champ `veto` force le rejet quel que soit le score (règle impérative).
