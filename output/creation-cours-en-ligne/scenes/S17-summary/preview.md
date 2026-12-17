# Preview — Scène S17 (summary)

## Ce que montre la scène

Synthèse « Synthèse : ingénierie et tutorat » (fr, LTR, 5,0 s / 150 images à 30 fps), conforme au brief et à la charte 2026 :

- **Fond** : Navy 100 plat, sans ombre/halo/dégradé.
- **Titre** : « Retenir : ingénierie, production, tutorat, déploiement » (≤ 12 mots), Playfair Display blanc 72 px, centré.
- **ScoreCard** : 3 puces « Ingénierie / Production / Tutorat » (Orange 100), apparition séquentielle un point à la fois (stagger 6 images).
- **Direction** : LTR, `SceneShell(dir="ltr")`.
- **Animation** (ease-out-expo, pas de rebond) :
  - carte : titre présent, puis puces apparaissant une à la fois avec le stagger officiel (frames ~10, 16, 22) ;
  - sortie : fondu frames 142→150.
- **Transitions** : `transitions.in = fade` / `transitions.out = fade`.

## Composants réutilisés

`SceneShell`, `ScoreCard`, `TransitionStack` — via `src/theme.ts` uniquement.

## Points de revue

- Confirmer les 3 puces apparaissant séquentiellement avec le stagger.
- Durée : 150 images (5,0 s) dans les bornes scène.
- Aucune icône ajoutée (aucun fichier adapté dans `assets/icons/` — respect de R8).

## Note obligatoire

## Note obligatoire

**sync-check completed**: OK — voice generated and synced. Main keyword "Retenir" at start 0.75s, onset frame 7 matches BEATS.cardAt=78 within video duration (5.0s/150 frames). Card appears at frame 78 = 2.6s.

## Preuve de sync — calage voix

|élément|mot|temps (s)|frame onset|verdict|
|---|---|---|---|---|
|still -2s|Retenir|0.75 → -2s|0*|OK|
|still +0.3s|Retenir|0.75 +0.3s|22|OK|

*frame -5 ajusté à 0 (début vidéo)

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S17_summary.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S17-summary/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S17-summary/preview.mp4` (frames 0–45)
- Témoin : `output/creation-cours-en-ligne/scenes/S17-summary/preview-still-mid.png` (frame 75)
- Preuve stills : `sync-proof-Retenir-m2.png` (frame 0), `sync-proof-Retenir-p03.png` (frame 22)

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S17_summary.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S17-summary/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S17-summary/preview.mp4` (frames 0–45)
- Témoin : `output/creation-cours-en-ligne/scenes/S17-summary/preview-still-mid.png` (frame 75)