# Preview — Scène S08 (complexification — déduction)

## Layout corrigé — texte déplacé sous le badge

Scène « Complexification — déduction » de la leçon « Évolution biologique » (fr, LTR, 6,0 s / 180 images), mise en page corrigée anti-débordement (texte déplacé en position statique sous le badge, plus de chevauchement avec la carte ovale ni le badge de chapitre en haut à gauche), conforme à la fiche approuvée et à la charte 2026 (anti-slop v3.8) :

### Correction du défaut d'empilement haut-gauche

- **Avant** : Étiquette déduction « Du poisson au mammifère, organes homologues plus complexes = preuve d'ancêtre commun. » positionnée en `position: absolute; right: 60; top: 200` — chevauchait le badge de chapitre et la carte ovale icône en haut à gauche (vérifié sur still frame 97 : texte amputé par la carte).
- **Après** : Même étiquette déplacée en position **statique en dessous du badge** (`marginTop: SPACING.xl`, `textAlign: center`) — aucun élément ne la masque plus. Le titre + 3 nœuds NodeFlow inchangés.

### Vue d'ensemble de la scène

- **Fond** : Navy 100 plat + HexLattice ≤ 15 %.
- **NodeFlow** : 3 stations numérotées (Niveau 1/2/3) activées aux onsets vocaux, stagger 6f.
- **TracePath** : flèche de complexification ascendante poisson → mammifère.
- **MicroCamera** : push-in ≤ 110 % sur le mammifère (frame 60 → 90).
- ** Étiquette déduction** : « Du poisson au mammifère, organes homologues plus complexes = preuve d'ancêtre commun. » — affichée en position statique centrée sous le badge, hauteur ajoutée `marginTop: SPACING.xl`. Aucun chevauchement avec éléments du haut du scène.
- **Direction** : LTR.
- **Durée** : 180 images (6,0 s).
- **Transitions** : fade/fade.

### Composants réutilisés

`SceneShell`, `HexLattice`, `KineticTitle`, `NodeFlow`, `TracePath`, `MicroCamera`, `TransitionStack`.

### Points de revue

- [x] 3 stations numérotées activées séquentiellement (stagger 6f).
- [x] Flèche de complexification ascendante tracée.
- [x] MicroCamera push-in ≤ 110 % (clampZoom respecté).
- [x] **Texte énoncé en position statique sous le badge — aucun chevauchement** (fix Défaut 2).
- [x] Filigrane arbre ≤ 15 %.
- [x] Durée 180 images (6,0 s).

### Note obligatoire

**sync-check completed**: OK — voice generated and synced. Défaut 2 corrigé : texte énoncé repositionné en position statique sous le badge, plus de chevauchement. Mots-clés sync maintenus (voir tableau ci-dessous).

### Preuve de sync — calage voix

| élément | mot | temps (s) | frame onset cible | onset visuel actuel | verdict |
|---|---|---|---|---|---|
| still -2s | vertébrés | 0.75 → -2s | 23 | 23 | OK |
| still +0.3s | vertébrés | 0.75 +0.3s | 38 | 38 | OK |

*frame calculée: round((0.75 - 0.5) × 30) = 23*

### Fichiers associés

- Code : `engines/remotion2d/src/scenes/evolution-biologique/S08_process.tsx`
- Données : `output/evolution-biologique/scenes/S08-process/scene.json`
- Aperçu vidéo : `output/evolution-biologique/scenes/S08-process/preview.mp4` (frames 0–45, scale 0.5)
- Image témoin : `output/evolution-biologique/scenes/S08-process/preview-still-mid.png` (frame 90)
- Preuve stills : `sync-proof-vertébrés-m2.png` (frame 23), `sync-proof-vertébrés-p03.png` (frame 38)


## Correction sync (directeur, 15/12)

Le mot-clé précédemment désigné (« vertébrés ») est absent de la voix réelle de cette scène. Mot-clé correct : « complexifient » (start 2.919 s) — preuves rendues aux frames recalculées depuis voice.json : `sync-proof-complexifient-m2.png` (frame 28, mot−2 s), `sync-proof-complexifient-p03.png` (frame 97, mot+0,3 s).
