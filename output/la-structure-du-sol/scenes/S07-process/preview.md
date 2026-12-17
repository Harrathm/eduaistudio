# Prévisualisation — S07 : Test de l'eau

## Scène

- **ID** : S07 — `la-structure-du-sol-s07-process`
- **Titre** : اختبار الماء (onScreenText AR : « الماء: موجود في مسام التربة »)
- **Durée** : 6,0 s = 180 images (30 fps)
- **Langue / Direction** : arabe (ar), RTL
- **Moteur** : Remotion
- **Engine ID** : `la-structure-du-sol-s07-process`

## Continuité (storyboard S07)

| Champ | Valeur |
|-------|--------|
| `learning_objective` | التعرف على الماء في مسام التربة |
| `scientific_concepts` | ["الماء", "البخار"] |
| `factsUsed` | ["F06"] |
| `incoming_context` | الهوموس identified كمادة organique (reçu de S06) |
| `outgoing_context` | الماء identified في المسام (transmis à S08) |
| `transitions.in` | cut — de l'humus à l'eau |
| `transitions.out` | cut — de l'eau aux sels |
| `visual_continuity_in` | أنبوب الاختبار |
| `visual_continuity_out` | أنبوب الاختبار |

## Chronologie (toutes durées en images, depuis `theme.ts`)

| Élément | Début | Fin | Détail |
|---------|-------|-----|--------|
| NodeFlow 3 éléments | 10 | 50 | Stagger 6, ease-out-expo |
| MicroCamera zoom | 0 | 6 | zoom ≤ 110% (`MOTION.zoomMax`) |
| Transition in (cut) | 0 | 6 | Découpe nette |
| Transition out (cut) | 174 | 180 | Découpe nette |

## Résultat de la prévisualisation

- **Compilation** : réussie (bundling 100 %, `tsc --noEmit` sans erreur)
- **Portail qualité** : 8/8 règles OK (`npm run verify`)
- **Rendu frames 0-1** : 2/2 frames rendus et encodés sans erreur
- **Fichier de prévisualisation** : `output/la-structure-du-sol/scenes/S07-process/preview.mp4`

## Composants utilisés

| Composant | Rôle dans S07 |
|-----------|---------------|
| `SceneShell` | Conteneur : fond Navy 100, dir="rtl" |
| `NodeFlow` | 3 éléments activés en stagger 6 |
| `MicroCamera` | Loupe sur détail, zoom ≤ 110% |
| `TransitionStack` | Cut in (0→6) + cut out (174→180) |

## Règles charte 2026 respectées

- ✅ Aucune couleur en dur — `theme.ts` uniquement
- ✅ `direction: rtl` pour l'arabe
- ✅ Pas de halo, pulsation, dégradé décoratif
- ✅ Easing `ease-out-expo`
- ✅ Stagger 6 images
- ✅ Un seul accent Orange 100 par écran
- ✅ Durée 180 images (6,0 s) — plan 4 « Chapitre 2 — Mécanisme / Démonstration »
- ✅ MicroCamera zoom ≤ 110%
- ✅ Aucune couleur littérale dans le code

## À reviewer

- Confirmer la lecture RTL du texte arabe
- Vérifier que les 3 éléments NodeFlow apparaissent avec stagger 6
- Vérifier que le zoom MicroCamera ne dépasse pas 110%
- Confirmer les transitions cut entre scènes de processus