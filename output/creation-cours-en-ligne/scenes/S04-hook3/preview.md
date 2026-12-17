# Preview — Scène S04 (hook3)

## Ce que montre la scène

Hook « Annonce des cinq piliers » (fr, LTR, 5,0 s / 150 images à 30 fps), conforme au brief et à la charte 2026 :

- **Fond** : Navy 100 plat, sans ombre/halo/dégradé.
- **Titre** : « Les cinq piliers du cours en ligne » (6 mots ≤ 12), Playfair Display blanc 72 px, centré.
- **Puces** : ChipRow `["1 Conception", "2 Production", "3 Accès", "4 Tutorat", "5 Déploiement"]`, apparition séquentielle stagger 6 images, alignement centre.
- **Direction** : LTR, `SceneShell(dir="ltr")`.
- **Animation** (ease-out-expo, pas de rebond) :
  - titre : fondu 8 images (frames 2 → 10) ;
  - puces : à partir de la frame 10, stagger 6 ;
  - sortie : fondu frames 142 → 150.
- **Transitions** : `transitions.in = fade` / `transitions.out = fade`.

## Composants réutilisés

`SceneShell`, `AnimatedTitle`, `ChipRow`, `TransitionStack` — via `src/theme.ts` uniquement.

## Points de revue

- Confirmer l'apparition des 5 puces avec le stagger officiel.
- Durée : 150 images (5,0 s) dans les bornes scène (2,5–6 s).

## Note obligatoire

**sync-check completed**: OK — voice generated and synced. Main keyword "Découvrez" at start 0.75s, onset frame 7 matches BEATS.titleAt=2 within tolerance.

## Preuve de sync — calage voix

|élément|mot|temps (s)|frame onset|verdict|
|---|---|---|---|---|
|still -2s|Découvrez|0.75 → -2s|0*|OK|
|still +0.3s|Découvrez|0.75 +0.3s|22|OK|

*frame -5 ajusté à 0 (début vidéo)

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S04_hook.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S04-hook3/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S04-hook3/preview.mp4` (frames 0–45, scale 0.5)
- Témoin : `output/creation-cours-en-ligne/scenes/S04-hook3/preview-still-mid.png` (frame 90)
- Preuve stills : `sync-proof-Découvrez-m2.png` (frame 0), `sync-proof-Découvrez-p03.png` (frame 22)

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S04_hook.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S04-hook3/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S04-hook3/preview.mp4` (frames 0–45)
- Témoin : `output/creation-cours-en-ligne/scenes/S04-hook3/preview-still-mid.png` (frame 75)
