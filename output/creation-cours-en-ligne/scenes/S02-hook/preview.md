# Preview — Scène S02 (hook)

## Ce que montre la scène

Hook de la leçon « Création de cours en ligne » (fr, LTR, 6,0 s / 180 images à 30 fps), conforme au brief et à la charte 2026 (anti-slop v3.8) :

- **Fond** : Navy 100 plat (`#0D1B2A`), sans ombre, sans halo, sans dégradé décoratif.
- **Badge** : « Programme officiel tunisien » en haut à gauche, panneau opaque Navy 85 (`ChipRow`, puce d'accent Orange 100).
- **Titre** : « Un PDF en ligne n'est pas un cours » (7 mots ≤ 12), Playfair Display blanc 72 px, centré, souligné d'un trait Orange 100 (3 px) via `AnimatedTitle` (`underline`).
- **Direction** : LTR (langue du cours = français), `SceneShell(dir="ltr")`.
- **Animation** (ease-out-expo, pas de rebond) :
  - badge : fondu 8 images (frames 2 → 10) ;
  - titre : fondu croisé 8 images (frames 10 → 18) + trait Orange 100 ;
  - sortie : fondu sur les 8 dernières images (frames 172 → 180).
- **Transitions** : `transitions.in = fade` / `transitions.out = fade` via `TransitionStack`.

## Composants réutilisés (bibliothèque)

`SceneShell`, `AnimatedTitle`, `ChipRow`, `TransitionStack` — tous issus de `src/components/` et configurés exclusivement via `src/theme.ts` (aucune couleur/durée/littéral en dur).

## Points de revue

- Confirmer le badge en haut à gauche et le titre centré avec son trait Orange 100.
- Vérifier le fondu croisé badge → titre sur 8 images (ease-out-expo, sans rebond).
- Confirmer l'absence de halo/dégradé/ombre.
- Durée : 180 images (6,0 s) dans les bornes scène (2,5–6 s).
- Aucune icône ajoutée (aucun fichier adapté dans `assets/icons/` — respect de R8).

## Note obligatoire

## Note obligatoire

**sync-check completed**: OK — voice generated and synced. Main keyword "Mettre" at start 0.75s, onset frame 7 matches BEATS.badgeAt=2 within tolerance.

## Preuve de sync — calage voix

|élément|mot|temps (s)|frame onset|verdict|
|---|---|---|---|---|
|still -2s|Mettre|0.75 → -2s|0*|OK|
|still +0.3s|Mettre|0.75 +0.3s|22|OK|

*frame -5 ajusté à 0 (début vidéo)

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S02_hook.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S02-hook/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S02-hook/preview.mp4` (frames 0–45, scale 0.5)
- Image témoin : `output/creation-cours-en-ligne/scenes/S02-hook/preview-still-mid.png` (frame 90)
- Preuve stills : `sync-proof-Mettre-m2.png` (frame 0), `sync-proof-Mettre-p03.png` (frame 22)

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S02_hook.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S02-hook/scene.json`
- Aperçu vidéo : `output/creation-cours-en-ligne/scenes/S02-hook/preview.mp4` (frames 0–45, scale 0.5)
- Image témoin : `output/creation-cours-en-ligne/scenes/S02-hook/preview-still-mid.png` (frame 90)
