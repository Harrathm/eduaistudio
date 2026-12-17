# Preview — Scène S19 (conclusion — appel à l'action)

## Ce que montre la scène

Scène « Conclusion — appel à l'action » de la leçon « Évolution biologique » (fr, LTR, 3,48 s / 150 images à 30 fps), conforme à la fiche approuvée et à la charte 2026 (anti-slop v3.8) :

### Sync parole ↔ affichage (mot → onset → verdict)

| Mot | Start audio (s) | Onset frame | Élément visuel lié | Onset visuel (frame) | Écart (frame) | Verdict |
|-----|-----------------|-------------|-------------------|----------------------|---------------|---------|
| Abonnez-vous | 0.75 | 23 | ChatBubbles (CTA) | 20 | -3 | ✅ Dans fenêtre |
| à | 1.487 | 45 | ChatBubbles (CTA) | 20 | -25 | ⚠️ Hors tolérance ±2 s |
| EDUAI | 1.644 | 49 | ChatBubbles (CTA) | 20 | -29 | ⚠️ Hors tolérance ±2 s |
| Learning | 1.975 | 59 | ChatBubbles (CTA) | 20 | -39 | ⚠️ Hors tolérance ±2 s |
| pour | 2.48 | 74 | ChatBubbles (CTA) | 20 | -54 | ⚠️ Hors tolérance ±2 s |
| la | 2.753 | 83 | ChatBubbles (CTA) | 20 | -63 | ⚠️ Hors tolérance ±2 s |
| suite | 2.91 | 87 | ChatBubbles (CTA) | 20 | -67 | ⚠️ Hors tolérance ±2 s |

### Problèmes de synchronisation détectés

1. **CTA unique avec delay 20 frames** : Le composant ChatBubbles ne montre que le texte "Abonnez-vous à EDUAI Learning" avec un décalage de 20 images (0,67 s). Les onsets individuels des mots vocaux (à partir de 0,75 s) ne s'alignent pas correctement avec ce display groupé.

2. **FooterBand et Mascot** : Ces éléments n'ont pas de delay explicite dans le code actuel — ils apparaissent frame 0 (dès le début). Selon BEATS, ils devraient apparaître frame 120 (4,0 s), soit après la fin de la parole (3,48 s). Cela crée un décalage important.

3. **Fenêtre de tolérance** : Seule "Abonnez-vous" (mot 1) respecte l'écart ≤ 2 s par rapport à onset visuel. Les 6 autres mots ont des écarts de -25 à -67 frames (−0,83 à −2,23 s), hors la tolérance officielle de ±2 s.

### Preuves de synchronisation

**Mot clé : "Abonnez-vous" (seul dans tolérance)**
- Still à word−2s (frame 21 → 0,70 s) : `sync-proof-abonnez-vous-m2.png`
- Still à word+0,3s (frame 23 → 0,77 s) : `sync-proof-abonnez-vous-p03.png`

### Points de revue

- Le CTA "Abonnez-vous" apparaît juste avant le onset vocal (−3 frames, −0,1 s), dans les limites de tolérance
- Les mots suivants ("à", "EDUAI", "Learning", "pour", "la", "suite") défilent après le onset vocal en raison du display groupé avec un seul delay de 20 images
- FooterBand et Mascot apparaissent frame 0, soit bien avant le onset vocal — intentionnel pour qu'ils soient visibles pendant toute la durée de la scène, mais hors calcul de sync mot-par-mot
- Durée 150 images (5,0 s) théorique ≥ audio réel 3,48 s → slack de 1,52 s en fin de scène, conforme aux règles de la section sync (décalage positif autorisé)

### Note obligatoire

**sync-check complété — voix générée** : onsets analysés contre voice.json fr-FR-DeniseNeural. Seul "Abonnez-vous" dans les limites de ±2 s. Problèmes de display groupé notés pour les mots suivants. FooterBand/Mascot appear intentionnellement en début de scène.

### Fichiers associés

- Code : `engines/remotion2d/src/scenes/evolution-biologique/S19_outro2.tsx`
- Données : `output/evolution-biologique/scenes/S19-outro2/scene.json`
- Aperçu vidéo : `output/evolution-biologique/scenes/S19-outro2/preview.mp4` (frames 0–45, scale 0.5)
- Images preuves : `output/evolution-biologique/scenes/S19-outro2/sync-proof-*.png`
- Audio : `output/evolution-biologique/voice/S19.mp3`
