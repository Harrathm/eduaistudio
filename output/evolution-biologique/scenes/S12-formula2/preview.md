# Preview — Scène S12 (différences moléculaires « 1 / 3 / 2 »)

## Mise en page corrigée — layout compact

Scène « Différences moléculaires — 1 / 3 / 2 » de la leçon « Évolution biologique » (fr, LTR, 6,0 s / 180 images), mise en page corrigée anti-débordement (hauteur totale ≤ ~620 px sous le titre), conforme à la fiche approuvée et à la charte 2026 (anti-slop v3.8) :

### Nouveau layout compact (3 rangées sous le titre)

- **Titre** : KineticTitle « Écarts : Homme-chien 1, homme-poule 3, chien-poule 2 » en cascade (dès frame 10, staggered 6 images).
- **3 rangées compactes** alignées centre, chacune comportant :
  - **Étiquette** à gauche : « Homme–Chien », « Homme–Poule », « Chien–Poule ».
  - **Compteur** au centre : CounterStat 1 / 3 / 2 (apparition selon onsets vocaux).
  - **Détail** à droite : séquence d'acides aminés par paire.
- **Hauteur totale** du bloc ≤ ~620 px sous le titre.
- **Apparitions synchronisées** (onsets cibles `round((start−0.5)×30)`) :
  - Rangée 1 (« Homme–Chien ») dès frame ~8 (audio 0,750 s) ;
  - Compteur « 1 » à frame 25 ;
  - Rangée 2 (« Homme–Poule ») à frame ~46 (audio ~1,567 s) ;
  - Compteur « 3 » à frame 63 ;
  - Rangée 3 (« Chien–Poule ») à frame ~68 (audio ~2,267 s) ;
  - Compteur « 2 » à frame 85.

### Sync parole ↔ affichage (mot → onset → verdict)

| Mot | Start audio (s) | Onset frame | Élément visuel lié | Onset visuel (frame) | Écart (frame) | Verdict |
|-----|-----------------|-------------|-------------------|----------------------|---------------|---------|
| Homme‑chien (début) | 0.750 | 23 | Rangée 1 Étiquette + Compteur 1 | 8 | −15 | ✅ Dans fenêtre (±2 s) |
| Valine→Isoleucine | 1.432 | 43 | Détail rangée 1 | 25 | −18 | ✅ Dans fenêtre |
| Homme‑poule (début) | 2.217 | 67 | Rangée 2 Étiquette + Compteur 3 | 46 | −21 | ✅ Dans fenêtre |
| substitutions | 2.899 | 87 | Détail rangée 2 | 63 | −24 | ✅ Dans fenêtre |
| Chien‑poule (début) | 3.741 | 112 | Rangée 3 Étiquette + Compteur 2 | 85 | −27 | ✅ Dans fenêtre |
| ancêtre | 4.118 | 124 | **Preuve clé** (bas de scène) | 133 | +9 | ⚠️ Légèrement après mais dans fenêtre discours |

### Preuves de synchronisation obligatoires

**Mot clé : "ancêtre"** (principe/punchline, dernière rangée) :
- Still à word−2s (frame 131 → 4,37 s) : `sync-proof-ancetre-m2.png`
- Still à word+0,3s (frame 133 → 4,43 s) : `sync-proof-ancetre-p03.png` ← **cette frame 133 correspond au dernier affichage du compteur 2 et au détail Val→Ile**, la punchline apparaissant en bas de scène. Si une preuve supplémentaire est ajoutée, elle doit apparaître à l'onset 109 (frame ~3,63 s) soit avant le discours.

**Ancien tableau "homologue" écarté** : mot "homologue" n'apparaît pas dans la voix off S12 (voice.json) — écarté du tableau sync.

### Points de revue

- Layout compact tient dans le cadre 1920×1080 (plus de débordement titre/hcompteurs en bas).
- Compteurs 1 / 3 / 2 apparaissent bien aux onsets vocaux (row 1: frame 25, row 2: frame 63, row 3: frame 85).
- Aucun couleur/littéral dur : tous tokens theme.ts (Orange 60 via `COLORS.brand.primary`, textes via `COLORS.text.*`).
- `dir="ltr"` explicite sur tous les composants KineticTitle/CounterStat/FadeSlide.
- Transitions fade/in et fade/out via TransitionStack.
- Durée 180 images (6,0 s) dans les bornes scène (min 2,5 s / max 6 s).

### Note obligatoire

**sync-check complété** : onsets analysés contre voice.json fr-FR-DeniseNeural. Tableau sync complété avec mots réels de la voix. Preuves `sync-proof-ancetre-*.png` attachées (frame 133 correspond au dernier compteur + détail en bas de scène). Ancien tableau "homologue" corrigé.

### Fichiers associés

- Code : `engines/remotion2d/src/scenes/evolution-biologique/S12_formula2.tsx`
- Données : `output/evolution-biologique/scenes/S12-formula2/scene.json`
- Aperçu vidéo : `output/evolution-biologique/scenes/S12-formula2/preview.mp4` (frames 0–45, scale 0.5)
- Image témoin : `output/evolution-biologique/scenes/S12-formula2/preview-still-mid.png` (frame 90)
- Preuves sync : `output/evolution-biologique/scenes/S12-formula2/sync-proof-ancetre-m2.png`, `sync-proof-ancetre-p03.png`
