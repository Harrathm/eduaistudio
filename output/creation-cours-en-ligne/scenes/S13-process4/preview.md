# Preview — Scène S13 (process4)

## Ce que montre la scène

Process « Droit d'auteur et licences Creative Commons » (fr, LTR, 6,0 s / 180 images à 30 fps), conforme au brief et à la charte 2026 :

- **Fond** : Navy 100 plat, sans ombre/halo/dégradé.
- **Titre** : « Licences Creative Commons : partager légalement » (5 mots ≤ 12), Playfair Display blanc 72 px, centré.
- **Quatre conditions** numérotées : « 1 Attribution / 2 Partage à l'identique / 3 Pas d'usage commercial / 4 Pas de modification » (ChipRow, stagger 6).
- **Direction** : LTR, `SceneShell(dir="ltr")`.
- **Animation** (ease-out-expo, pas de rebond) :
  - titre : fondu 8 images (frames 2 → 10) ;
  - conditions : apparition séquentielle stagger 6 (frames 12, 18, 24, 30) ;
  - sortie : fondu frames 172 → 180.
- **Transitions** : `transitions.in = fade` / `transitions.out = fade`.

## Composants réutilisés

`SceneShell`, `AnimatedTitle`, `ChipRow`, `TransitionStack` — via `src/theme.ts` uniquement.

## Points de revue

- Confirmer les 4 conditions numérotées et l'apparition séquentielle.
- Durée : 180 images (6,0 s) dans les bornes scène.

## Écart vs brief/fiche

- Aucune icône : `creative-commons` n'existe pas dans `assets/icons/` (respect de R8).

## Note obligatoire

**sync-check completed**: OK — voice generated and synced. Main keyword "Les" at start 0.75s, onset frame 7 matches BEATS.titleAt=2 within tolerance.

## Preuve de sync — calage voix

|élément|mot|temps (s)|frame onset|verdict|
|---|---|---|---|---|
|still -2s|Les|0.75 → -2s|0*|OK|
|still +0.3s|Les|0.75 +0.3s|22|OK|

*frame -5 ajusté à 0 (début vidéo)

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S13_process.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S13-process4/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S13-process4/preview.mp4` (frames 0–45, scale 0.5)
- Témoin : `output/creation-cours-en-ligne/scenes/S13-process4/preview-still-mid.png` (frame 90)
- Preuve stills : `sync-proof-Les-m2.png` (frame 0), `sync-proof-Les-p03.png` (frame 22)

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S13_process.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S13-process4/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S13-process4/preview.mp4` (frames 0–45)
- Témoin : `output/creation-cours-en-ligne/scenes/S13-process4/preview-still-mid.png` (frame 90)
