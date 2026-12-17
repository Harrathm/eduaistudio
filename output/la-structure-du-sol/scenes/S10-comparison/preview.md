# Prévisualisation — S10 : Test de perméabilité

## Scène

- **ID** : S10 — `la-structure-du-sol-s10-comparison`
- **Titre** : اختبار النفاذية (onScreenText AR : « النفاذية: الرمل أسرع من الطين »)
- **Durée** : 6,0 s = 180 images (30 fps)
- **Langue / Direction** : arabe (ar), RTL
- **Moteur** : Remotion
- **Engine ID** : `la-structure-du-sol-s10-comparison`

## Continuité (storyboard S10)

| Champ | Valeur |
|-------|--------|
| `learning_objective` | مقارنة النفاذية بين الرمل والطين |
| `scientific_concepts` | ["النفةذية", "التربة الرملية", "التربة الطينية"] |
| `factsUsed` | ["F07", "F09"] |
| `incoming_context` | كل المكونات identified، التربة في قمع (reçu de S09) |
| `outgoing_context` | الرمل più permeable من الطين (transmis à S11) |
| `transitions.in` | zoom — des composants aux propriétés |
| `transitions.out` | cut — de la perméabilité à la rétention |
| `visual_continuity_in` | التربة في قمع |
| `visual_continuity_out` | نفس الجهاز |

## Chronologie (toutes durées en images, depuis `theme.ts`)

| Élément | Début | Fin | Détail |
|---------|-------|-----|--------|
| ComparisonSplit deux plateaux | 10 | 50 | Gauche: rargile, Droite: argile |
| CounterStat « النفاذية » | 10 | 50 | Orange 60 pour les chiffres |
| Transition in (zoom) | 0 | 6 | Zoom vers le dispositif |
| Transition out (cut) | 174 | 180 | Découpe nette |

## Résultat de la prévisualisation

- **Compilation** : réussie (bundling 100 %, `tsc --noEmit` sans erreur)
- **Portail qualité** : 8/8 règles OK (`npm run verify`)
- **Rendu frames 0-1** : 2/2 frames rendus et encodés sans erreur
- **Fichier de prévisualisation** : `output/la-structure-du-sol/scenes/S10-comparison/preview.mp4`

## Composants utilisés

| Composant | Rôle dans S10 |
|-----------|---------------|
| `SceneShell` | Conteneur : fond Navy 100, dir="rtl" |
| `ComparisonSplit` | Deux panneaux côte à côte (sable vs argile) |
| `CounterStat` | Compteur de perméabilité |
| `TransitionStack` | Zoom in (0→6) + cut out (174→180) |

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
- Confirmer la transition zoom-in depuis S09