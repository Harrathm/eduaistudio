# Preview — Scène S07 (concept3)

## Ce que montre la scène

Concept « L'enseignant devient concepteur » (fr, LTR, 6,0 s / 180 images à 30 fps), conforme au brief et à la charte 2026 :

- **Fond** : Navy 100 plat, sans ombre/halo/dégradé.
- **Titre** : « L'enseignant = concepteur de cours » (5 mots ≤ 12), Playfair Display blanc 72 px, centré.
- **Flux séquentiel** : trois nœuds numérotés « 1 Analyse / 2 Conception / 3 Production » (cercle Orange 100 + libellé crème), reliés par deux flèches SmartArrow vers la droite (LTR).
- **Direction** : LTR, `SceneShell(dir="ltr")`.
- **Animation** (ease-out-expo, pas de rebond) :
  - titre : fondu 8 images (frames 2 → 10) ;
  - nœud 1 : frames 10 → 18 ; flèche 1→2 : frames 20 → 34 ;
  - nœud 2 : frames 36 → 44 ; flèche 2→3 : frames 46 → 60 ;
  - nœud 3 : frames 62 → 70 ;
  - sortie : fondu frames 172 → 180.
- **Transitions** : `transitions.in = fade` / `transitions.out = fade`.

## Composants réutilisés

`SceneShell`, `AnimatedTitle`, `SmartArrow`, `TransitionStack` — via `src/theme.ts` uniquement.

## Points de revue

- Confirmer les 3 nœuds orange numérotés et les 2 flèches droites entre eux.
- Vérifier l'apparition séquentielle avec stagger.
- Durée : 180 images (6,0 s) dans les bornes scène.

## Écart vs brief/fiche

- `DiagramLabel` cité au stub mais non utilisé (SmartArrow + nœuds CSS suffisent et sont plus stables).

## Note obligatoire

**sync-check completed**: recalé — nœud 2 « Conception » retardé à la frame 106 et nœud 3 « Production » à la frame 133 (onsets cibles des mots à 4,028 s et 4,935 s) ; flèche 1 à la frame 99, flèche 2 à la frame 120 ; nœud 1 aligné sur « analyse » (3,575 s → frame 92). Aucun dépassement : dernier mot « production » terminé à 5,514 s < 6,0 s.

## Preuve de sync — recalage audio

| élémént | mot | temps (s) | frame onset | verdict |
|---|---|---|---|---|
| still -2s | analyse | 3.575 → -2s | 47 | recalé |
| still +0.3s | analyse | 3.575 +0.3s | 116 | recalé |
| still -2s | conception | 4.028 → -2s | 61 | recalé |
| still +0.3s | conception | 4.028 +0.3s | 130 | recalé |
| still -2s | production | 4.935 → -2s | 88 | recalé |
| still +0.3s | production | 4.935 +0.3s | 157 | recalé |

- Preuve stills : `sync-proof-analyse-m2.png` (frame 47), `sync-proof-analyse-p03.png` (frame 116), `sync-proof-conception-m2.png` (frame 61), `sync-proof-conception-p03.png` (frame 130), `sync-proof-production-m2.png` (frame 88), `sync-proof-production-p03.png` (frame 157)

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S07_concept.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S07-concept3/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S07-concept3/preview.mp4` (frames 0–45)
- Témoin : `output/creation-cours-en-ligne/scenes/S07-concept3/preview-still-mid.png` (frame 90)
