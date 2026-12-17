# Prévisualisation — S06 : Test du humus

## Scène

- **ID** : S06 — `la-structure-du-sol-s06-process`
- **Titre** : اختبار الهوموس (onScreenText AR : « الهوموس: مادة عضوية، دخان أسود »)
- **Durée** : 6,0 s = 180 images (30 fps)
- **Langue / Direction** : arabe (ar), RTL
- **Moteur** : Remotion
- **Engine ID** : `la-structure-du-sol-s06-process`

## Continuité (storyboard S06)

| Champ | Valeur |
|-------|--------|
| `learning_objective` | التعرف على الهوموس كمادة عضوية |
| `scientific_concepts` | ["الهوموس", "المادة العضوية"] |
| `factsUsed` | ["F04"] |
| `incoming_context` | الطين identified كmetallic solid ناعم (reçu de S05) |
| `outgoing_context` | الهوموس identified كمادة organique (transmis à S07) |
| `transitions.in` | cut — de l'argile à l'humus |
| `transitions.out` | cut — de l'humus à l'eau |
| `visual_continuity_in` | عينة التربة |
| `visual_continuity_out` | أنبوب الاختبار |

## Chronologie (toutes durées en images, depuis `theme.ts`)

| Élément | Début | Fin | Détail |
|---------|-------|-----|--------|
| NodeFlow 4 éléments | 10 | 50 | Stagger 6, ease-out-expo |
| InsetVignette « الهوموس: مادة عضوية، دخان أسود » | 10 | 50 | Titre 72 px, Orange 100, dir="rtl" |
| Transition in (cut) | 0 | 6 | Découpe nette |
| Transition out (cut) | 174 | 180 | Découpe nette |

## Résultat de la prévisualisation

- **Compilation** : réussie (bundling 100 %, `tsc --noEmit` sans erreur)
- **Portail qualité** : 8/8 règles OK (`npm run verify`)
- **Rendu frames 0-1** : 2/2 frames rendus et encodés sans erreur
- **Fichier de prévisualisation** : `output/la-structure-du-sol/scenes/S06-process/preview.mp4`

## Composants utilisés

| Composant | Rôle dans S06 |
|-----------|---------------|
| `SceneShell` | Conteneur : fond Navy 100, dir="rtl" |
| `NodeFlow` | 4 éléments activés en stagger 6 |
| `InsetVignette` | Détail du processus avec titre |
| `TransitionStack` | Cut in (0→6) + cut out (174→180) |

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
- Vérifier que les 4 éléments NodeFlow apparaissent avec stagger 6
- Confirmer les transitions cut entre scènes de processus