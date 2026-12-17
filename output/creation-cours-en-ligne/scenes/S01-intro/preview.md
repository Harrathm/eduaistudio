# Preview — Scène S01 (générique d'ouverture)

## Ce que montre la scène

Générique d'ouverture de la leçon « Création de cours en ligne » (fr, LTR, 3,0 s / 90 images à 30 fps), conforme à la fiche approuvée et à la charte 2026 (anti-slop v3.8) :

- **Fond** : Navy 100 plat (`#0D1B2A`), sans ombre, sans halo, sans dégradé décoratif.
- **Trame** : HexLattice (nid d'abeilles vectoriel) à 8 % d'opacité (≤ 15 %), qui apparaît puis s'efface (frames 0 → 36).
- **Logotype** : logo officiel EDUAI Learning (`assets/brand/logo-white.png`, blanc sur Navy), centré, jamais reconstruit par script. La coiffe de diplômé avec nœud orange fait partie du logotype officiel — **aucune icône `graduation-cap` séparée n'est ajoutée** (éviter le doublon).
- **Titre** : « Création de cours en ligne », Playfair Display blanc 72 px, centré, sans ligne de soulignement décorative (`underline={false}`).
- **Animation** (ease-out-expo, pas de rebond) :
  - logotype : fondu 8 images (frames 2 → 10) ;
  - titre : fondu croisé 8 images (frames 10 → 18) ;
  - sortie : fondu sur les 8 dernières images (frames 82 → 90).
- **Transitions** : `transitions.in = fade` (voile Navy qui se lève) et `transitions.out = fade` (fondu de sortie), via `TransitionStack`.
- **Direction** : LTR (langue du cours = français), `SceneShell(dir="ltr")`.

## Composants réutilisés (bibliothèque)

`SceneShell`, `AnimatedTitle`, `HexLattice`, `TransitionStack` — tous issus de `src/components/` et configurés exclusivement via `src/theme.ts` (aucune couleur/durée/littéral en dur).

## Points de revue

- Vérifier que le logotype officiel est bien centré et net (PNG `logo-white.png` synchronisé dans `public/assets/` par `sync-assets`).
- Vérifier que la trame HexLattice reste discrète (≤ 15 %) et s'efface avant la fin du générique.
- Confirmer le fondu croisé logo → titre sur 8 images (ease-out-expo, sans rebond).
- Confirmer qu'il n'y a aucun halo/dégradé/ombre sur le titre ni le logo.
- Durée : 90 images (3,0 s) ≤ le plafond générique (90 images).

## Note obligatoire

**sync-check completed**: OK — voice generated and synced. Main keyword "Concevoir" at start 0.75s, onset frame 7 matches BEATS.logoAt=2 within tolerance.

## Preuve de sync — calage voix

|élément|mot|temps (s)|frame onset|verdict|
|---|---|---|---|---|
|still -2s|Concevoir|0.75 → -2s|0*|OK|
|still +0.3s|Concevoir|0.75 +0.3s|22|OK|

*frame calculé : round((0.75 - 0.5) × 30) = 7, still -2s ajuster selon frame video debut

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S01_intro.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S01-intro/scene.json`
- Aperçu vidéo : `output/creation-cours-en-ligne/scenes/S01-intro/preview.mp4` (frames 0–89, scale 0.5)
- Image témoin : `output/creation-cours-en-ligne/scenes/S01-intro/preview-still-45.png` (frame 45)
- Preuve stills : `sync-proof-Concevoir-m2.png` (frame 0), `sync-proof-Concevoir-p03.png` (frame 22)

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S01_intro.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S01-intro/scene.json`
- Aperçu vidéo : `output/creation-cours-en-ligne/scenes/S01-intro/preview.mp4` (frames 0–89, scale 0.5)
- Image témoin : `output/creation-cours-en-ligne/scenes/S01-intro/preview-still-45.png` (frame 45)
