# Prévisualisation — S11 : Test de rétention

## Scène

- **ID** : S11 — `la-structure-du-sol-s11-comparison`
- **Titre** : اختبار الاستباقية (onScreenText AR : « الاستباقية: الطين يحتفظ بماء أكثر »)
- **Durée** : 6,0 s = 180 images (30 fps)
- **Langue / Direction** : arabe (ar), RTL
- **Moteur** : Remotion
- **Engine ID** : `la-structure-du-sol-s11-comparison`

## Continuité (storyboard S11)

| Champ | Valeur |
|-------|--------|
| `learning_objective` | مقارنة الاستباقية بين الرمل والطين |
| `scientific_concepts` | ["الاستباقية", "التربة الطينية"] |
| `factsUsed` | ["F08", "F10"] |
| `incoming_context` | الرمل più permeable من الطين (reçu de S10) |
| `outgoing_context` | الطين più retentif من الرمل، كل الخصائص مقارنة (transmis à S12) |
| `transitions.in` | cut — de la perméabilité à la rétention |
| `transitions.out` | fade — de la comparaison à la synthèse |
| `visual_continuity_in` | نفس الجهاز |
| `visual_continuity_out` | بطاقة ملخص |

## Chronologie (toutes durées en images, depuis `theme.ts`)

| Élément | Début | Fin | Détail |
|---------|-------|-----|--------|
| ComparisonSplit deux plateaux | 10 | 50 | Gauche: rargile, Droite: argile |
| CounterStat « الاستباقية » | 10 | 50 | Orange 60 pour les chiffres |
| Transition in (cut) | 0 | 6 | Découpe nette |
| Transition out (fade) | 174 | 180 | Voile Navy qui descend |

## Résultat de la prévisualisation

- **Compilation** : réussie (bundling 100 %, `tsc --noEmit` sans erreur)
- **Portail qualité** : 8/8 règles OK (`npm run verify`)
- **Rendu frames 0-1** : 2/2 frames rendus et encodés sans erreur
- **Fichier de prévisualisation** : `output/la-structure-du-sol/scenes/S11-comparison/preview.mp4`

## Composants utilisés

| Composant | Rôle dans S11 |
|-----------|---------------|
| `SceneShell` | Conteneur : fond Navy 100, dir="rtl" |
| `ComparisonSplit` | Deux panneaux côte à côte (sable vs argile) |
| `CounterStat` | Compteur de rétention d'eau |
| `TransitionStack` | Cut in (0→6) + fade out (174→180) |

## Règles charte 2026 respectées

- ✅ Aucune couleur en dur — `theme.ts` uniquement
- ✅ `direction: rtl` pour l'arabe
- ✅ Pas de halo, pulsation, dégradé décoratif
- ✅ Easing `ease-out-expo`
- ✅ Stagger 6 images
- ✅ Un seul accent Orange 100 par écran
- ✅ Durée 180 images (6,0 s) — plan 4 « Chapitre 2 — Mécanisme / Démonstration »
- ✅ Aucune couleur littérale dans le code

## À reviewer

- Confirmer la lecture RTL du texte arabe
- Vérifier les deux panneaux ComparisonSplit bien alignés
- Confirmer la transition fade-out vers S12