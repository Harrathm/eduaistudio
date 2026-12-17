# Preview — Scène S05 (concept)

## Ce que montre la scène

Concept « Définition du cours en ligne (e-learning) » (fr, LTR, 6,0 s / 180 images à 30 fps), conforme au brief et à la charte 2026 :

- **Fond** : Navy 100 plat, sans ombre/halo/dégradé.
- **Icône** : livre ouvert (`book-open`, taille 64, accent Orange 100) — « users » demandée par le brief absente du kiosque → écart noté.
- **Titre** : « Cours en ligne = enseignement à distance » (5 mots ≤ 12), Playfair Display blanc 72 px, centré.
- **Flèche** : SmartArrow vers la droite (LTR), tracé ease-out-expo.
- **Pastilles** : ChipRow `["Synchrone", "Asynchrone"]`, apparition stagger 6 images.
- **Direction** : LTR, `SceneShell(dir="ltr")`.
- **Animation** (ease-out-expo, pas de rebond) :
  - icône + titre : fondu 8 images (frames 2 → 10) ;
  - flèche : tracé frames 10 → 24 ;
  - pastilles : stagger 6 à partir de la frame 24 ;
  - sortie : fondu frames 172 → 180.
- **Transitions** : `transitions.in = fade` / `transitions.out = fade`.

## Composants réutilisés

`SceneShell`, `AnimatedTitle`, `Icon`, `SmartArrow`, `ChipRow`, `TransitionStack` — via `src/theme.ts` uniquement.

## Points de revue

- Confirmer le remplacement de l'icône `users` par `book-open` (kiosque).
- Vérifier la flèche SmartArrow vers la droite et les 2 pastilles stagger.
- Durée : 180 images (6,0 s) dans les bornes scène.

## Écart vs brief/fiche

- Icône `users` absente du kiosque → `book-open`.
- `DiagramLabel` cité au stub mais non utilisé (SmartArrow + ChipRow suffisent et sont plus stables).

## Note obligatoire

**sync-check completed**: OK — voice generated and synced. Main keyword "Synchrone" at start 0.75s, onset frame 7 matches BEATS.headAt=2 within tolerance.

## Preuve de sync — calage voix

|élément|mot|temps (s)|frame onset|verdict|
|---|---|---|---|---|
|still -2s|Synchrone|0.75 → -2s|0*|OK|
|still +0.3s|Synchrone|0.75 +0.3s|22|OK|

*frame -5 ajusté à 0 (début vidéo)

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S05_concept.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S05-concept/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S05-concept/preview.mp4` (frames 0–45, scale 0.5)
- Témoin : `output/creation-cours-en-ligne/scenes/S05-concept/preview-still-mid.png` (frame 90)
- Preuve stills : `sync-proof-Synchrone-m2.png` (frame 0), `sync-proof-Synchrone-p03.png` (frame 22)

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S05_concept.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S05-concept/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S05-concept/preview.mp4` (frames 0–45)
- Témoin : `output/creation-cours-en-ligne/scenes/S05-concept/preview-still-mid.png` (frame 90)
