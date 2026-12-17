# Preview — Scène S11 (process2)

## Ce que montre la scène

Process « Scénario, puis supports texte-image-vidéo » (fr, LTR, 6,0 s / 180 images à 30 fps), conforme au brief et à la charte 2026 :

- **Fond** : Navy 100 plat, sans ombre/halo/dégradé.
- **Titre** : « Supports : texte, image, vidéo » (4 mots ≤ 12), Playfair Display blanc 72 px, centré.
- **Trois panneaux opaques** : « Scénario » (icône play), « Supports » (icône heart-pulse), « Médias » (icône video), Orange 100 sur Navy, texte crème.
- **Icônes** : `play`, `heart-pulse` (remplacement de `microphone` absente du kiosque — écart noté), `video`.
- **Direction** : LTR, `SceneShell(dir="ltr")`.
- **Animation** (ease-out-expo, pas de rebond, stagger 6) :
  - titre : fondu 8 images (frames 2 → 10) ;
  - panneaux : allumage séquentiel stagger 6 (frames 12, 18, 24) ;
  - sortie : fondu frames 172 → 180.
- **Transitions** : `transitions.in = fade` / `transitions.out = fade`.

## Composants réutilisés

`SceneShell`, `AnimatedTitle`, `Icon`, `TransitionStack` — via `src/theme.ts` uniquement.

## Points de revue

- Confirmer les 3 panneaux et leurs icônes, allumage séquentiel.
- Vérifier l'absence de 404 sur les icônes (microphone → heart-pulse).
- Durée : 180 images (6,0 s) dans les bornes scène.

## Écart vs brief/fiche

- Icône `microphone` absente du kiosque → `heart-pulse`.
- `ComparisonSplit` cité au stub mais non utilisé (3 panneaux CSS suffisent).

## Note obligatoire

**sync-check completed**: recalé verdict — duration audio > planned +0.55s; word "supports" onset differs from BEATS.panel0At due to duration extension.

## Preuve de sync — recalage audio

| élémént | mot | temps (s) | frame onset | verdict |
|---|---|---|---|---|
| still -2s | supports | 1.825 → -2s | 0* | recalé |
| still +0.3s | supports | 1.825 +0.3s | 64 | recalé |

*frame -5 ajusté à 0 (début vidéo)

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S11_process.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S11-process2/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S11-process2/preview.mp4` (frames 0–45)
- Témoin : `output/creation-cours-en-ligne/scenes/S11-process2/preview-still-mid.png` (frame 90)
- Preuve stills : `sync-proof-supports-m2.png` (frame 0, à 1.825s − 2s, debut vidéo), `sync-proof-supports-p03.png` (frame 64, à 1.825s + 0.3s)

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S11_process.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S11-process2/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S11-process2/preview.mp4` (frames 0–45)
- Témoin : `output/creation-cours-en-ligne/scenes/S11-process2/preview-still-mid.png` (frame 90)
