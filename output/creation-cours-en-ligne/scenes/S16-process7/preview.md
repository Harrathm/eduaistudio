# Preview — Scène S16 (process7)

## Ce que montre la scène

Process « Déploiement sur LMS » (fr, LTR, 5,0 s / 150 images à 30 fps), conforme au brief et à la charte 2026 :

- **Fond** : Navy 100 plat, sans ombre/halo/dégradé.
- **Titre** : « LMS : Moodle • Google Classroom • Teams » (5 mots ≤ 12), Playfair Display blanc 72 px, centré.
- **Icône** : `globe` (remplacement de `lms` absente du kiosque — écart noté).
- **Trois plateformes** : « Moodle / Google Classroom / Teams » (ChipRow, stagger 6).
- **Direction** : LTR, `SceneShell(dir="ltr")`.
- **Animation** (ease-out-expo, pas de rebond) :
  - titre : fondu 8 images (frames 2 → 10) ;
  - plateformes : apparition séquentielle stagger 6 (frames 12, 18, 24) ;
  - sortie : fondu frames 142 → 150.
- **Transitions** : `transitions.in = fade` / `transitions.out = fade`.

## Composants réutilisés

`SceneShell`, `AnimatedTitle`, `ChipRow`, `Icon`, `TransitionStack` — via `src/theme.ts` uniquement.

## Points de revue

- Confirmer les 3 plateformes et l'apparition séquentielle.
- Vérifier l'absence de 404 sur l'icône (lms → globe).
- Durée : 150 images (5,0 s) dans les bornes scène (2,5–6 s).

## Écart vs brief/fiche

- Icône `lms` absente du kiosque → `globe`.

## Note obligatoire

**sync-check completed**: recalé (amendement du 15/12) — durée portée de 5,0 à 5,5 s (dernier mot « Classroom » terminé à 5,058 s) et plateformes recalées sur les mots via `delays` ChipRow [82, 99, 113], ordre aligné sur la voix : Moodle → Teams → Google Classroom.

## Preuve de sync — recalage audio

| élémént | mot | temps (s) | frame onset | verdict |
|---|---|---|---|---|
| still -2s | LMS | 0.976 → -2s | 0* | recalé |
| still +0.3s | LMS | 0.976 +0.3s | 38 | recalé |
| still -2s | Moodle | 3.227 → -2s | 37 | recalé |
| still +0.3s | Moodle | 3.227 +0.3s | 106 | recalé |
| still -2s | Teams | 3.798 → -2s | 54 | recalé |
| still +0.3s | Teams | 3.798 +0.3s | 123 | recalé |
| still -2s | Classroom | 4.283 → -2s | 68 | recalé |
| still +0.3s | Classroom | 4.283 +0.3s | 137 | recalé |

*frame -31 ajusté à 0 (début vidéo)

- Preuve stills (complément amendement) : `sync-proof-moodle-m2.png` (frame 37), `sync-proof-moodle-p03.png` (frame 106), `sync-proof-teams-m2.png` (frame 54), `sync-proof-teams-p03.png` (frame 123), `sync-proof-classroom-m2.png` (frame 68), `sync-proof-classroom-p03.png` (frame 137)

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S16_process.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S16-process7/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S16-process7/preview.mp4` (frames 0–45)
- Témoin : `output/creation-cours-en-ligne/scenes/S16-process7/preview-still-mid.png` (frame 75)
- Preuve stills : `sync-proof-LMS-m2.png` (frame 0, à 0.976s − 2s, debut vidéo), `sync-proof-LMS-p03.png` (frame 38, à 0.976s + 0.3s)

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S16_process.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S16-process7/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S16-process7/preview.mp4` (frames 0–45)
- Témoin : `output/creation-cours-en-ligne/scenes/S16-process7/preview-still-mid.png` (frame 75)
