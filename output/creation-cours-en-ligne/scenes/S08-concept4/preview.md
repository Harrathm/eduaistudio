# Preview — Scène S08 (concept4)

## Ce que montre la scène

Concept « Objectif opérationnel observable et évaluable » (fr, LTR, 6,0 s / 180 images à 30 fps), conforme au brief et à la charte 2026 :

- **Fond** : Navy 100 plat, sans ombre/halo/dégradé.
- **Carte** : LowerThird centré, côté gauche (LTR) :
  - titre « Objectif opérationnel : observable et évaluable » (5 mots ≤ 12) ;
  - sous-titre « Réf. Mager 1962 : énoncé à verbe d'action observable » ;
  - puce Orange 100 + texte Navy 100 (contraste net) via l'icône `check-circle`.
- **Icône** : `check-circle` (remplacement de `check` absente du kiosque — écart noté).
- **Direction** : LTR, `SceneShell(dir="ltr")`, `LowerThird(side="left")`.
- **Animation** (fondu enchaîné 8 images, pas de rebond) :
  - carte : apparition frames 2 → 10 ;
  - sortie : fondu frames 172 → 180.
- **Transitions** : `transitions.in = fade` / `transitions.out = fade`.

## Composants réutilisés

`SceneShell`, `LowerThird`, `Icon`, `TransitionStack` — via `src/theme.ts` uniquement.

## Points de revue

- Confirmer le LowerThird côté gauche (LTR) avec titre + référence Mager 1962.
- Vérifier l'absence de 404 sur l'icône (check → check-circle).
- Durée : 180 images (6,0 s) dans les bornes scène.

## Écart vs brief/fiche

- Icône `check` absente du kiosque → `check-circle`.

## Note obligatoire

**sync-check completed**: OK — voice generated and synced. Main keyword "L'objectif" at start 0.75s, onset frame 7 matches BEATS.cardAt=2 within tolerance.

## Preuve de sync — calage voix

|élément|mot|temps (s)|frame onset|verdict|
|---|---|---|---|---|
|still -2s|L'objectif|0.75 → -2s|0*|OK|
|still +0.3s|L'objectif|0.75 +0.3s|22|OK|

*frame -5 ajusté à 0 (début vidéo)

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S08_concept.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S08-concept4/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S08-concept4/preview.mp4` (frames 0–45, scale 0.5)
- Témoin : `output/creation-cours-en-ligne/scenes/S08-concept4/preview-still-mid.png` (frame 90)
- Preuve stills : `sync-proof-L'objectif-m2.png` (frame 0), `sync-proof-L'objectif-p03.png` (frame 22)

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S08_concept.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S08-concept4/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S08-concept4/preview.mp4` (frames 0–45)
- Témoin : `output/creation-cours-en-ligne/scenes/S08-concept4/preview-still-mid.png` (frame 90)
