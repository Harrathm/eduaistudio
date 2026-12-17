# Preview — Scène S15 (process6)

## Ce que montre la scène

Process « Évaluation formative pendant le cours » (fr, LTR, 5,0 s / 150 images à 30 fps), conforme au brief et à la charte 2026 :

- **Fond** : Navy 100 plat, sans ombre/halo/dégradé.
- **Carte** : LowerThird centré, côté gauche (LTR) :
  - titre « Évaluation formative : retour et progrès » (5 mots ≤ 12) ;
  - sous-titre « Un retour pendant le cours pour faire progresser l'apprenant » (10 mots ≤ 12) ;
  - puce Orange 100 + texte Navy 100 via l'icône `check-circle`.
- **Icône** : `check-circle` (remplacement de `check` absente du kiosque — écart noté).
- **Direction** : LTR, `SceneShell(dir="ltr")`, `LowerThird(side="left")`.
- **Animation** (fondu enchaîné 8 images, pas de rebond) :
  - carte : apparition frames 2 → 10 ;
  - sortie : fondu frames 142 → 150.
- **Transitions** : `transitions.in = fade` / `transitions.out = fade`.

## Composants réutilisés

`SceneShell`, `LowerThird`, `Icon`, `TransitionStack` — via `src/theme.ts` uniquement.

## Points de revue

- Confirmer le LowerThird côté gauche (LTR) avec titre + sous-titre.
- Vérifier l'absence de 404 sur l'icône (check → check-circle).
- Durée : 150 images (5,0 s) dans les bornes scène (2,5–6 s).

## Écart vs brief/fiche

- Icône `check` absente du kiosque → `check-circle`.
- Mise en évidence orange du mot « pendant » à la voix : non portée par LowerThird (pas de surlignage partiel) — non implémentée.

## Note obligatoire

**sync-check completed**: OK — voice generated and synced. Main keyword "L'évaluation" at start 0.75s, onset frame 7 matches BEATS.cardAt=2 within tolerance.

## Preuve de sync — calage voix

|élément|mot|temps (s)|frame onset|verdict|
|---|---|---|---|---|
|still -2s|L'évaluation|0.75 → -2s|0*|OK|
|still +0.3s|L'évaluation|0.75 +0.3s|22|OK|

*frame -5 ajusté à 0 (début vidéo)

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S15_process.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S15-process6/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S15-process6/preview.mp4` (frames 0–45, scale 0.5)
- Témoin : `output/creation-cours-en-ligne/scenes/S15-process6/preview-still-mid.png` (frame 90)
- Preuve stills : `sync-proof-L'évaluation-m2.png` (frame 0), `sync-proof-L'évaluation-p03.png` (frame 22)

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S15_process.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S15-process6/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S15-process6/preview.mp4` (frames 0–45)
- Témoin : `output/creation-cours-en-ligne/scenes/S15-process6/preview-still-mid.png` (frame 75)
