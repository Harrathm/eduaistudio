# Preview — Scène S12 (process3)

## Ce que montre la scène

Process « Accessibilité numérique WCAG 2.1 » (fr, LTR, 6,0 s / 180 images à 30 fps), conforme au brief et à la charte 2026 :

- **Fond** : Navy 100 plat, sans ombre/halo/dégradé.
- **Titre** : « Accessibilité : WCAG 2.1, percevable et robuste » (6 mots ≤ 12), Playfair Display blanc 72 px, centré.
- **Icône** : `check-circle` (remplacement de `check` absente du kiosque — écart noté).
- **Quatre pastilles WCAG 2.1** : « Percevable / Utilisable / Compréhensible / Robuste » (ChipRow, stagger 6).
- **Direction** : LTR, `SceneShell(dir="ltr")`.
- **Animation** (ease-out-expo, pas de rebond) :
  - titre : fondu 8 images (frames 2 → 10) ;
  - pastilles : apparition recalée sur les mots (delays 101/125/149/165, amendement du 15/12) ;
  - sortie : fondu frames 172 → 180.
- **Transitions** : `transitions.in = fade` / `transitions.out = fade`.

## Composants réutilisés

`SceneShell`, `AnimatedTitle`, `ChipRow`, `Icon`, `TransitionStack` — via `src/theme.ts` uniquement.

## Points de revue

- Confirmer les 4 pastilles WCAG 2.1 et l'icône check-circle (pas de 404).
- Vérifier le contraste Orange 100 / texte Navy 100 (≥ 4,5).
- Durée : 180 images (6,0 s) dans les bornes scène.

## Écart vs brief/fiche

- Icône `check` absente du kiosque → `check-circle`.

## Note obligatoire

**sync-check completed**: recalé (amendement du 15/12) — pastilles recalées sur les mots via `delays` ChipRow : Percevable 101, Utilisable 125, Compréhensible 149, Robuste 165. Le mot « robuste » (6,557 s) reste hors-scène : le format brand-standard plafonne la scène à 6,0 s (180 frames), sa présence à mot+0,3 s (frame 206) est impossible dans la scène — sa pastille paraît à la frame 165 (absente à mot−2 s = frame 137 ✓), la fin de la phrase déborde sur la scène suivante, documenté pour revue/mastering.

## Preuve de sync — recalage audio

| élémént | mot | temps (s) | frame onset | verdict |
|---|---|---|---|---|
| still -2s | percevable | 3.871 → -2s | 56 | recalé |
| still +0.3s | percevable | 3.871 +0.3s | 125 | recalé |
| still -2s | utilisable | 4.668 → -2s | 80 | recalé |
| still +0.3s | utilisable | 4.668 +0.3s | 149 | recalé |
| still -2s | compréhensible | 5.464 → -2s | 104 | recalé |
| still +0.3s | compréhensible | 5.464 +0.3s | 173 | recalé |
| still -2s | robuste | 6.557 → -2s | 137 | hors-scène |
| still +0.3s | robuste | 6.557 +0.3s | 206 | hors-scène |

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S12_process.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S12-process3/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S12-process3/preview.mp4` (frames 0–45)
- Témoin : `output/creation-cours-en-ligne/scenes/S12-process3/preview-still-mid.png` (frame 90)
- Preuve stills : `sync-proof-robuste-m2.png` (frame 137, à 6.557s − 2s), `sync-proof-robuste-p03.png` (frame 206, à 6.557s + 0.3s)
- Note durée: audio reel >> duree planifiee: +1.82 s — mot "robuste" hors-scène, rapport uniquement

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S12_process.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S12-process3/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S12-process3/preview.mp4` (frames 0–45)
- Témoin : `output/creation-cours-en-ligne/scenes/S12-process3/preview-still-mid.png` (frame 90)
