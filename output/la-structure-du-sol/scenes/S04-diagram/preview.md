# Prévisualisation — S04 : Test du sable

## Scène

- **ID** : S04 — `la-structure-du-sol-s04-diagram`
- **Titre** : اختبار الرمل (onScreenText AR : « الرمل: مادة معدنية صلبة »)
- **Durée** : 6,0 s = 180 images (30 fps)
- **Langue / Direction** : arabe (ar), RTL
- **Moteur** : Remotion
- **Engine ID** : `la-structure-du-sol-s04-diagram`

## Continuité (storyboard S04)

| Champ | Valeur |
|-------|--------|
| `learning_objective` | التعرف على الرمل كمادة معدنية صلبة |
| `scientific_concepts` | ["الرمل", "المادة المعدنية الصلبة"] |
| `factsUsed` | ["F02"] |
| `incoming_context` | عينة جاهزة للاختبارات (reçu de S03) |
| `outgoing_context` | الرمل identified كmetallic solid (transmis à S05) |
| `transitions.in` | cut — de l'observation au test du sable |
| `transitions.out` | cut — du sable à l'argile |
| `visual_continuity_in` | عينة التربة |
| `visual_continuity_out` | اللوحة الزجاجية |

## Chronologie (toutes durées en images, depuis `theme.ts`)

| Élément | Début | Fin | Détail |
|---------|-------|-----|--------|
| DiagramLabel « الرمل: مادة معدنية صلبة » | 10 | 50 | Blanc/titre 72 px, Orange 100 (un seul accent fort), dir="rtl" |
| DiagramLabel « خدش الصفيحتين » | 10 | 46 | Label 38 px, dir="rtl" |
| MicroCamera zoom | 0 | 6 | zoom ≤ 110% (`MOTION.zoomMax`) |
| Plaque gauche (verre) | 0 | 180 | Bordure `COLORS.bg.raised` |
| Plaque droite (verre) | 0 | 180 | Bordure `COLORS.bg.raised` |
| Transition in (cut) | 0 | 6 | Découpe nette |
| Transition out (cut) | 174 | 180 | Découpe nette |

## Résultat de la prévisualisation

- **Compilation** : réussie (bundling 100 %, `tsc --noEmit` sans erreur)
- **Portail qualité** : 8/8 règles OK (`npm run verify`)
- **Rendu frames 0-1** : 2/2 frames rendus et encodés sans erreur
- **Fichier de prévisualisation** : `output/la-structure-du-sol/scenes/S04-diagram/preview.mp4`

## Composants utilisés

| Composant | Rôle dans S04 |
|-----------|---------------|
| `SceneShell` | Conteneur : fond Navy 100 (`COLORS.bg.deep`), dir="rtl", pas de chapitre, pas de logo-watermark, pas de barre de progression |
| `DiagramLabel` | Labels du diagramme, texte arabe RTL, Orange 100 pour l'accent |
| `MicroCamera` | Loupe sur détail, zoom ≤ 110% (`MOTION.zoomMax`) |
| `TransitionStack` | Cut in (0→6) + cut out (174→180) |

## Règles charte 2026 respectées

- ✅ Aucune couleur en dur — tout provient de `theme.ts` (`COLORS.bg.deep`, `COLORS.bg.raised`, `COLORS.brand.primary`, `TEXT_SIZES`, `STAGGER`, `EASING`, `DUR`, `MOTION`)
- ✅ `direction: rtl` pour l'arabe (`SceneShell.dir="rtl"`)
- ✅ Aucun halo, aucune pulsation, aucun dégradé décoratif (anti-slop v3.8)
- ✅ Easing unique : `ease-out-expo` (`EASING` depuis `theme.ts`)
- ✅ Stagger 6 images entre éléments successifs (`STAGGER`)
- ✅ Un seul accent Orange 100 fort par écran (titre du sable)
- ✅ Durée 180 images (6,0 s) — plan 3 « Chapitre 1 — Mise en contexte & Vocabulaire »
- ✅ Aucune couleur littérale (`#FF6B2B`, `#0D1B2A`…) dans le code
- ✅ MicroCamera zoom ≤ 110% (`MOTION.zoomMax`)

## À reviewer

- Confirmer la lecture RTL du texte arabe (mots de droite à gauche)
- Vérifier que les deux plaques de verre sont bien positionnées côte à côte
- Vérifier que le zoom MicroCamera ne dépasse pas 110%
- Confirmer l'unique accent Orange 100 sur le titre
- Confirmer les transitions cut (pas de fade entre scènes de test)