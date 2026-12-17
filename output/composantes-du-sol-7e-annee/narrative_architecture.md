# Narrative Architecture — composantes-du-sol-7e-annee

> Produit par : Narrative Architect (Étape 6 du workflow 14 étapes)
> Date : 2026-12-17
> Slug : composantes-du-sol-7e-annee
> Langue : ar | Format : lesson-full (420 s, 853 mots, 18 scènes)

## 1. Fil conducteur

**« Une poignée de terre n'est pas une matière : décompose-la, détecte chaque composant, puis mesure comment l'eau la traverse et y reste. »**

## 2. Structure narrative

- **Introduction** (S01-S03) : question + objectifs + carte du mélange.
- **Développement** (S04-S15) : quatre investigations (minéral, organique, eau/sels, air), classification des types, cas détaillé argileux, deux mesures.
- **Conclusion** (S16-S18) : rappel actif, carte de synthèse, CTA.

## 3. Rôle de chaque scène — les trois questions

| Scène | Pourquoi maintenant ? | Lien avec la précédente | Prépare pour la suivante |
|-------|------------------------|--------------------------|--------------------------|
| S01 | Accrocher par la question | — (ouverture) | La carte des composants |
| S02 | Donner la feuille de route | Répond à la question de S01 par les objectifs | Le cadre général S03 |
| S03 | Poser le mélange en 4 familles | Exécute les objectifs annoncés | Le détail composant par composant |
| S04 | Identifier les minéraux solides | Détaille la zone minérale de S03 | Leur vérification expérimentale S05 |
| S05 | Prouver sable/argile | Vérifie l'affirmation de S04 | Le passage à l'organique S06 |
| S06 | Définir l'humus et sa source | Contraste avec l'origine minérale S04 | Son test au feu S07 |
| S07 | Prouver l'humus | Vérifie l'hypothèse combustible de S06 | La famille liquide S08 |
| S08 | Expliquer eau + sels dissous | Complète les solides (S04,S06) | Leurs deux détections S09 |
| S09 | Prouver eau et sels | Vérifie les deux sources de S08 | Le dernier composant (air) S10 |
| S10 | Expliquer l'entrée de l'air | Dernier cadre de la carte S03 | Sa preuve par les bulles S11 |
| S11 | Prouver l'air piégé | Vérifie l'infiltration de S10 | La classification des types S12 |
| S12 | Classer les 4 types de sols | Synthèse des proportions vues | Le cas argileux détaillé S13 |
| S13 | Analyser la terre argileuse | Approfondit un type de S12 | La quantification S14-S15 |
| S14 | Mesurer la perméabilité | Rend mesurable la « faible perméabilité » de S13 | La rétention mesurée S15 |
| S15 | Mesurer la rétention | Pendant quantitatif de S14 | Le rappel actif S16 |
| S16 | Tester la mémoire | Récapitule avant synthèse | La carte corrective S17 |
| S17 | Synthétiser | Corrige/valide les réponses de S16 | La clôture S18 |
| S18 | Clore + CTA | Ferme la boucle de S01 | Révision via la fiche jointe |

## 4. Transitions entre scènes

Toutes en `fade` (8 images), chacune justifiée dans `storyboard.json → transitions.in/out_justification` avec `prepares_next_scene` et un élément visuel conservé (`visual_continuity_in/out`) :

- Couleurs fixes par composant : minéraux brun #8F5610, humus encre #14303A, eau verre #9CCFD3, air blanc.
- Magenta réservé à l'élément en cours de changement (règle Science Lab).

## 5. Question centrale et sa résolution

- **Ouverture (S01)** : « هل هي صخر مفتّت؟ » — Non : un mélange.
- **Résolution (S17)** : la carte récapitulative ferme toutes les questions ouvertes des scènes précédentes.

## 6. Décisions du Narrative Architect

- Structure en investigations alternées concept/processus (S04→S05, S06→S07, S08→S09, S10→S11) pour garder le rythme.
- Le quiz (S16) est placé avant la synthèse pour créer un rappel actif, pas après.

---
*Généré par : Narrative Architect — EDUAI Motion Studio v3.9*
*Statut : validé (graphe acyclique, Continuity Engine OK)*
