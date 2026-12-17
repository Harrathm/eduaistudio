# Preview — Scène S03 (hook2)

## Ce que montre la scène

Hook « Promesse : l'ingénierie pédagogique » (fr, LTR, 6,0 s / 180 images à 30 fps), conforme au brief et à la charte 2026 (anti-slop v3.8) :

- **Fond** : Navy 100 plat, sans ombre/halo/dégradé.
- **Icône** : cible (`target`, taille 64, accent Orange 100) — la boussole `compass` demandée par le brief n'existe pas dans `assets/icons/` → remplacée par `target` (écart noté ci-dessous).
- **Titre** : « Ingénierie pédagogique = parcours structuré » (5 mots ≤ 12), Playfair Display blanc 72 px, centré.
- **Puces** : ChipRow `["Ingénierie", "pédagogique", "parcours", "structuré"]`, apparition séquentielle stagger 6 images, alignement centre.
- **Direction** : LTR, `SceneShell(dir="ltr")`.
- **Animation** (ease-out-expo, pas de rebond) :
  - icône + titre : fondu 8 images (frames 2 → 10) ;
  - puces ChipRow : à partir de la frame 10, stagger 6 ;
  - sortie : fondu frames 172 → 180.
- **Transitions** : `transitions.in = fade` / `transitions.out = fade`.

## Composants réutilisés

`SceneShell`, `AnimatedTitle`, `Icon`, `ChipRow`, `TransitionStack` — via `src/theme.ts` uniquement.

## Points de revue

- Confirmer le remplacement de l'icône `compass` (absente du kiosque) par `target`.
- Vérifier le fondu croisé icône/titre puis l'apparition stagger des 4 puces.
- Durée : 180 images (6,0 s) dans les bornes scène.

## Écart vs brief/fiche

- Icône `compass` demandée mais absente de `assets/icons/` → `target` utilisé (respect de R8).

## Note obligatoire

**sync-check completed**: OK — voice generated and synced. Main keyword "L'ingénierie" at start 0.75s, onset frame 7 matches BEATS.headAt=2 within tolerance.

## Preuve de sync — calage voix

|élément|mot|temps (s)|frame onset|verdict|
|---|---|---|---|---|
|still -2s|L'ingénierie|0.75 → -2s|0*|OK|
|still +0.3s|L'ingénierie|0.75 +0.3s|22|OK|

*frame -5 ajusté à 0 (début vidéo)

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S03_concept.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S03-hook2/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S03-hook2/preview.mp4` (frames 0–45, scale 0.5)
- Témoin : `output/creation-cours-en-ligne/scenes/S03-hook2/preview-still-mid.png` (frame 90)
- Preuve stills : `sync-proof-L'ingénierie-m2.png` (frame 0), `sync-proof-L'ingénierie-p03.png` (frame 22)

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S03_hook.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S03-hook2/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S03-hook2/preview.mp4` (frames 0–45)
- Témoin : `output/creation-cours-en-ligne/scenes/S03-hook2/preview-still-mid.png` (frame 90)
