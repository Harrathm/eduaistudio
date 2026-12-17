# Prévisualisation — S02 : Accroche / Problématique

## Scène

- **ID** : S02 — `la-structure-du-sol-s02-hook`
- **Titre** : الإشكالية — composant التربة (onScreenText AR : « ما composant التربة؟ كيف تتعرف على كل composant؟ »)
- **Durée** : 6,0 s = 180 images (30 fps)
- **Langue / Direction** : arabe (ar), RTL
- **Moteur** : Remotion
- **Engine ID** : `la-structure-du-sol-s02-hook`

## Continuité (storyboard S02)

| Champ | Valeur |
|-------|--------|
| `learning_objective` | صياغة الإشكالية المركزية: composant التربة |
| `scientific_concepts` | ["التربة", "المكونات"] |
| `factsUsed` | ["F01"] |
| `incoming_context` | موضوع التربة كماءل للétude (reçu de S01) |
| `outgoing_context` | composant التربة كعنصر دراسي (transmis à S03) |
| `transitions.in` | fade — de la marque au contenu |
| `transitions.out` | slide — de la question à l'observation |
| `visual_continuity_in` | الخلفية البحرية |
| `visual_continuity_out` | composant التربة |

## Chronologie (toutes durées en images, depuis `theme.ts`)

| Élément | Début | Fin | Détail |
|---------|-------|-----|--------|
| BadgePanel « البرنامج الرسمي tunisien » | 0 | 8 | Apparition ease-out-expo, filet Orange 30, fanion Orange 100 ≤ 2 % |
| KineticTitle question élève | 10 | 46 | Blanc 72 px, soulignée Orange 100 (un seul accent fort), wordStagger = 6, dir="rtl" |
| Characters (duo enseignante-élève) | 16 | 24 | Cluster latéral gauche (RTL), stagger 6 |
| ChatBubbles (réponse tuteur IA) | 22 | 30 | 400 ms après le début de la question (frame 10 + 12 images), dir="rtl" |
| Transition in (fade) | 0 | 8 | Voile Navy qui se lève |
| Transition out (slide) | 172 | 180 | Panneau qui sort vers la gauche (RTL) |

## Résultat de la prévisualisation

- **Compilation** : réussie (bundling 100 %, `tsc --noEmit` sans erreur)
- **Portail qualité** : 8/8 règles OK (`npm run verify`)
- **Rendu frames 0-1** : 2/2 frames rendus et encodés sans erreur
- **Fichier de prévisualisation** : `output/la-structure-du-sol/scenes/S02-hook/preview.mp4`

## Composants utilisés

| Composant | Rôle dans S02 |
|-----------|---------------|
| `SceneShell` | Conteneur : fond Navy 100 (`COLORS.bg.deep`), dir="rtl", pas de chapitre, pas de logo-watermark, pas de barre de progression |
| `BadgePanel` | Badge « البرنامج الرسمي tunisien » en tête de colonne, delay=0, dir="rtl" |
| `KineticTitle` | Question élève « composant التربة؟ comment reconnaître chaque composant？ » en cascade, align.center, size=72, underline, dir="rtl" |
| `Characters` | Duo enseignante-élève, size=100, stagger=6, delay=16, alignSelf="flex-end" (gauche en RTL) |
| `ChatBubbles` | Bulle réponse IA, delay=22 (400 ms après question), maxWidth=340, domain="geology", alignSelf="flex-end" |
| `TransitionStack` | Fade in (0→8) + slide out (172→180) |

## Règles charte 2026 respectées

- ✅ Aucune couleur en dur — tout provient de `theme.ts` (`COLORS`, `domainColor`, `EASING`, `DUR`, `STAGGER`, `TEXT_SIZES`, `SPACING`)
- ✅ `direction: rtl` pour l'arabe (`SceneShell.dir="rtl"`, `BadgePanel.dir="rtl"`, `KineticTitle.dir="rtl"`)
- ✅ Aucun halo, aucune pulsation, aucun dégradé décoratif (anti-slop v3.8)
- ✅ Easing unique : `ease-out-expo` (`EASING` depuis `theme.ts`)
- ✅ Stagger 6 images entre éléments successifs (`STAGGER`)
- ✅ Un seul accent Orange 100 fort par écran (soulignement de la question élève)
- ✅ Durée 180 images (6,0 s) — plan 2 « Accroche & Problématique »
- ✅ Aucune couleur littérale (`#FF6B2B`, `#0D1B2A`…) dans le code

## À reviewer

- Confirmer la lecture RTL du texte arabe (mots de droite à gauche)
- Vérifier que la bulle IA apparaît bien 400 ms après le début de la question (frame 22)
- Vérifier que le duo enseignante-élève est positionné à gauche (sens RTL)
- Confirmer l'unique accent Orange 100 sur le soulignement de la question
