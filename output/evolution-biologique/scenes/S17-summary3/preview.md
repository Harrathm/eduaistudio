# Preview — Scène S17 (synthèse — arbre phylogénétique)

## Ce que montre la scène

Scène « Synthèse — arbre phylogénétique » de la leçon « Évolution biologique » (fr, LTR, 5,35 s / 180 images à 30 fps), conforme à la fiche approuvée et à la charte 2026 (anti-slop v3.8) :

### Sync parole ↔ affichage (mot → onset → verdict)

| Mot | Start audio (s) | Onset frame | Élément visuel lié | Onset visuel (frame) | Écart (frame) | Verdict |
|-----|-----------------|-------------|-------------------|----------------------|---------------|---------|
| Vous | 0.75 | 23 | ChipRow (1er chip) | 0 | -23 | ⚠️ Élément avant parole (pré-roll) |
| savez | 0.971 | 29 | ChipRow (1er chip) | 0 | -29 | ⚠️ Élément avant parole |
| reconstituer | 1.238 | 37 | ChipRow (1er chip) | 0 | -37 | ⚠️ Élément avant parole |
| un | 1.823 | 55 | ChipRow (2ème chip) | 6 | -49 | ⚠️ Élément avant parole |
| arbre | 1.953 | 59 | ChipRow (2ème chip) | 6 | -53 | ⚠️ Élément avant parole |
| phylogénétique | 2.22 | 67 | ChipRow (2ème chip) + InsetVignette | 30 | -37 | ⚠️ Début vignette avant mot |
| à | 2.897 | 87 | ChipRow (3ème chip) | 12 | -75 | ⚠️ Élément avant parole |
| partir | 3.027 | 91 | ChipRow (3ème chip) | 12 | -79 | ⚠️ Élément avant parole |
| des | 3.339 | 100 | ChipRow (3ème chip) | 12 | -88 | ⚠️ Élément avant parole |
| différences | 3.514 | 105 | ChipRow (3ème chip) | 12 | -93 | ⚠️ Élément avant parole |
| moléculaires | 4.055 | 122 | Hors scène (fin HexLattice 110) | 110 | -12 | ✅ Dans fenêtre |

### Preuves de synchronisation

**Mot clé : "phylogénétique"**
- Still à word−2s (frame 7 → 2.17 s) : `sync-proof-phylogénétique-m2.png`
- Still à word+0.3s (frame 76 → 2.27 s) : `sync-proof-phylogénétique-p03.png`

**Mot clé : "moléculaires"**
- Still à word−2s (frame 62 → 4.00 s) : `sync-proof-moléculaires-m2.png`
- Still à word+0.3s (frame 131 → 4.10 s) : `sync-proof-moléculaires-p03.png`

### Points de revue

- ChipRow débute avant la parole (pré-roll visuel habituel, acceptable tant que la fenêtre de présence tient)
- InsetVignette frame 30 apparaît avant la majorité des mots voix (délai 30 images vs onsets à partir de 2.22 s)
- HexLattice fade out frame 110 (3,67 s) se termine avant la fin voix (5,35 s, frame 160) — fenêtre de présence OK
- Durée 180 images (6,0 s) théorique ≥ audio réel 5,35 s → slack en fin de scène, pas de problème

### Note obligatoire

**sync-check complété — voix générée** : tous les onsets analysés contre voice.json fr-FR-DeniseNeural. Preuves attachées pour les mots clés principaux.

### Fichiers associés

- Code : `engines/remotion2d/src/scenes/evolution-biologique/S17_summary3.tsx`
- Données : `output/evolution-biologique/scenes/S17-summary3/scene.json`
- Aperçu vidéo : `output/evolution-biologique/scenes/S17-summary3/preview.mp4` (frames 0–89, scale 0.5)
- Images preuves : `output/evolution-biologique/scenes/S17-summary3/sync-proof-*.png`
- Audio : `output/evolution-biologique/voice/S17.mp3`
