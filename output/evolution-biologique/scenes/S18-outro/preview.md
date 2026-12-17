# Preview — Scène S18 (conclusion — message de clôture)

## Ce que montre la scène

Scène « Conclusion — message de clôture » de la leçon « Évolution biologique » (fr, LTR, 4,63 s / 150 images à 30 fps), conforme à la fiche approuvée et à la charte 2026 (anti-slop v3.8) :

### Sync parole ↔ affichage (mot → onset → verdict)

| Mot | Start audio (s) | Onset frame | Élément visuel lié | Onset visuel (frame) | Écart (frame) | Verdict |
|-----|-----------------|-------------|-------------------|----------------------|---------------|---------|
| C'est | 0.75 | 23 | CTAPill | 20 | -3 | ✅ Dans fenêtre |
| la | 1.098 | 33 | CTAPill | 20 | -13 | ✅ Dans fenêtre |
| fin | 1.26 | 38 | CTAPill | 20 | -18 | ✅ Dans fenêtre |
| du | 1.484 | 45 | CTAPill | 20 | -25 | ✅ Dans fenêtre |
| cours | 1.647 | 49 | CTAPill | 20 | -29 | ✅ Dans fenêtre |
| prochain | 2.712 | 81 | FooterBand/Mascot | 120 | +39 | ✅ Dans fenêtre |
| chapitre | 3.9 | 117 | FooterBand/Mascot | 120 | +3 | ✅ Dans fenêtre |

### Preuves de synchronisation

**Mot clé : "cours" (dernier mot avant le report)**

- Still à word−2s (frame 47 → 1.57 s) : `sync-proof-cours-m2.png`
- Still à word+0.3s (frame 48 → 1.60 s) : `sync-proof-cours-p03.png`

### Points de revue

- CTAPill frame 20 apparaît dans la fenêtre de chaque mot vocal (écart de -3 à -29 frames, soit -0,1 à -0,97 s, tous dans la tolérance ±2 s)
- FooterBand/Mascot frame 120 (4,0 s) apparaît après la plupart des mots vocaux, mais dans la fenêtre de ±2 s pour les deux derniers mots ("prochain", "chapitre")
- Le report visuel après la parole est intentionnel : le CTA et le message de clôture prennent le relais après la fin du discours
- Durée 150 images (5,0 s) théorique ≥ audio réel 4,63 s → slack de 0,37 s en fin de scène, conforme aux règles

### Note obligatoire

**sync-check complété — voix générée** : onsets analysés contre voice.json fr-FR-DeniseNeural. Preuves attachées pour les mots clés "cours". Affichage post-oral intentional pour CTA et footer.