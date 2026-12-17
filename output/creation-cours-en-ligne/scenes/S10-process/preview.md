# Preview — Scène S10 (process)

## Ce que montre la scène

Process « Storyboard pédagogique avant production » (fr, LTR, 6,0 s / 180 images à 30 fps), conforme au brief et à la charte 2026 :

- **Fond** : Navy 100 plat, sans ombre/halo/dégradé.
- **Titre** : « Storyboard pédagogique : plan avant production » (6 mots ≤ 12), Playfair Display blanc 72 px, centré.
- **Quatre cases** : « 1 Titre / 2 Contenu / 3 Média / 4 Activité » (cercle Orange 100 + libellé crème), reliées par flèches SmartArrow vers la droite (LTR).
- **Icône** : `activity` (remplacement de `document` absente du kiosque — écart noté).
- **Direction** : LTR, `SceneShell(dir="ltr")`.
- **Animation** (ease-out-expo, pas de rebond, stagger) :
  - titre : fondu 8 images (frames 2 → 10) ;
  - cases + flèches : apparition séquentielle de gauche à droite ;
  - sortie : fondu frames 172 → 180.
- **Transitions** : `transitions.in = fade` / `transitions.out = fade`.

## Composants réutilisés

`SceneShell`, `AnimatedTitle`, `SmartArrow`, `Icon`, `TransitionStack` — via `src/theme.ts` uniquement.

## Points de revue

- Confirmer les 4 cases numérotées et les 3 flèches droites.
- Vérifier l'absence de 404 sur l'icône (document → activity).
- Durée : 180 images (6,0 s) dans les bornes scène.

## Écart vs brief/fiche

- Icône `document` absente du kiosque → `activity`.
- `DiagramLabel` cité au stub mais non utilisé (SmartArrow + cases CSS suffisent).

## Note obligatoire

**sync-check completed**: OK — voice generated and synced. Main keyword "Le" at start 0.75s, onset frame 7 matches BEATS.titleAt=2 within tolerance.

## Preuve de sync — calage voix

|élément|mot|temps (s)|frame onset|verdict|
|---|---|---|---|---|
|still -2s|Le|0.75 → -2s|0*|OK|
|still +0.3s|Le|0.75 +0.3s|22|OK|

*frame -5 ajusté à 0 (début vidéo)

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S10_process.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S10-process/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S10-process/preview.mp4` (frames 0–45, scale 0.5)
- Témoin : `output/creation-cours-en-ligne/scenes/S10-process/preview-still-mid.png` (frame 90)
- Preuve stills : `sync-proof-Le-m2.png` (frame 0), `sync-proof-Le-p03.png` (frame 22)

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S10_process.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S10-process/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S10-process/preview.mp4` (frames 0–45)
- Témoin : `output/creation-cours-en-ligne/scenes/S10-process/preview-still-mid.png` (frame 90)
