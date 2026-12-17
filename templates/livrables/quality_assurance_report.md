# Rapport d'Assurance Qualité (QA Report) — {{slug}}

**Livrable du Scientific Pedagogical QC** — Étape du pipeline v3.9  
**Généré le** : {{generatedAt}}  
**Leçon** : {{lessonId}} — {{title}}  
**Format** : {{format}}  
**Reviewer** : {{reviewer}}

---

## 1. Décision finale

| Champ | Valeur |
|-------|--------|
| **Statut** | {{status}} |
| **Score global** | {{overallScore}} / 100 |
| **Décision** | {{finalDecision}} |
| **Veto appliqué** | {{vetoApplied}} |
| **Raison du veto** | {{vetoReason}} |

> **Important** : le score n'est **jamais** une preuve automatique de qualité. Le rapport distingue la part **mesurée par code** (déterministe, calculée par `scripts/quality_score.py`) de la part **jugée par le reviewer** (qualitatif, avec justification et références de scènes).

---

## 2. Seuils de validation

| Statut | Plage de score | Signification |
|--------|---------------|---------------|
| Validé | 90–100 | Approbation directe |
| Conditionnel | 80–89 | Approbation avec corrections mineures tracées dans le registre |
| Révision obligatoire | < 80 | Révision complète requise avant approbation |
| Rejeté (veto) | N/A | Erreur scientifique majeure ou contradiction pédagogique fondamentale — rejet quel que soit le score |

---

## 3. Décomposition par critère (100 points)

| Critère | Score | Max | Source | Justification | Scènes concernées |
|---------|-------|-----|--------|---------------|-------------------|
| Exactitude scientifique | {{scientificScore}} | 25 | {{scientificSource}} | {{scientificJust}} | {{scientificScenes}} |
| Cohérence pédagogique | {{pedagogicalScore}} | 20 | {{pedagogicalSource}} | {{pedagogicalJust}} | {{pedagogicalScenes}} |
| Continuité narrative | {{narrativeScore}} | 20 | {{narrativeSource}} | {{narrativeJust}} | {{narrativeScenes}} |
| Correspondance narration/animation | {{narrationScore}} | 15 | {{narrationSource}} | {{narrationJust}} | {{narrationScenes}} |
| Continuité visuelle | {{visualScore}} | 10 | {{visualSource}} | {{visualJust}} | {{visualScenes}} |
| Rythme audiovisuel | {{rhythmScore}} | 10 | {{rhythmSource}} | {{rhythmJust}} | {{rhythmScenes}} |
| **Total** | {{overallScore}} | **100** | | | |

*Source : `code` = calcul déterministe par `scripts/quality_score.py` ; `reviewer` = jugement qualitatif du reviewer ; `mixed` = combiné.*

---

## 4. Vérifications déterministes (part code)

| Vérification | Checked | Passed | Failed | Détails |
|--------------|---------|--------|--------|---------|
| Traçabilité des faits (factsUsed ⊂ lesson.facts) | {{factsChecked}} | {{factsPassed}} | {{factsFailed}} | {{factsDetails}} |
| Traçabilité des termes (onScreenText ⊂ keyTerms) | {{termsChecked}} | {{termsPassed}} | {{termsFailed}} | {{termsDetails}} |
| Validité du DAG (acyclicité, ordre topologique) | {{dagChecked}} | {{dagPassed}} | {{dagFailed}} | {{dagDetails}} |
| Miroir des transitions (in(Sn) = out(Sn-1)) | {{transChecked}} | {{transPassed}} | {{transFailed}} | {{transDetails}} |
| Cohérence durée/mots (écart ≤ 20 %) | {{durChecked}} | {{durPassed}} | {{durFailed}} | {{durDetails}} |
| Cohérence V-refs (présents dans bible) | {{vrefChecked}} | {{vrefPassed}} | {{vrefFailed}} | {{vrefDetails}} |
| Couverture des objectifs | {{objChecked}} | {{objPassed}} | {{objFailed}} | {{objDetails}} |

---

## 5. Veto (règle impérative)

| Champ | Valeur |
|-------|--------|
| Veto appliqué | {{vetoApplied}} |
| Raison | {{vetoReason}} |
| Scène concernée | {{vetoScene}} |
| Fait concerné | {{vetoFact}} |

> Si `vetoApplied: true`, le statut est **rejected** quel que soit le score. Une erreur scientifique majeure ou une contradiction pédagogique fondamentale entraîne le rejet total.

---

## 6. Trois passes du reviewer

| Passe | Scope | Reviewer | Statut | Notes |
|-------|-------|----------|--------|-------|
| Passe 1 | Script / documents (lesson.json, blueprints) | {{p1Reviewer}} | {{p1Status}} | {{p1Notes}} |
| Passe 2 | Storyboard + continuité (storyboard.json, continuity.json, bible) | {{p2Reviewer}} | {{p2Status}} | {{p2Notes}} |
| Passe 3 | Rendu final (vidéo assemblée) | {{p3Reviewer}} | {{p3Status}} | {{p3Notes}} |

---

## 7. Registre de corrections

| ID | Passe | Scène | Gravité | Statut | Description | Re-review requise | Re-reviewé par | Date |
|----|-------|-------|---------|--------|-------------|-------------------|----------------|------|
{{correctionsTable}}

> Toute correction de haute gravité (`severity: high`) doit faire l'objet d'une re-review (`reReviewRequired: true`) avant approbation. L'approbation est interdite tant qu'une correction de haute gravité n'est pas re-reviewée.

---

## 8. Notes du reviewer

{{reviewerNotes}}

---

## 9. Règles de qualité

- Le score n'est **jamais** une preuve automatique de qualité.
- Toute affirmation scientifique doit correspondre à un fait de `lesson.json` (Fxx) ou être signalée « à vérifier ».
- Aucune modification des moteurs Remotion / Manim / Blender n'est autorisée dans ce rapport.
- Le reviewer doit avoir relu chaque correction avant toute approbation.

---

*Gabarit v3.9 — EDUAI Motion Studio. Conforme à `schemas/quality_report.schema.json`.*
