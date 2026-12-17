# Quality Assurance Report — composantes-du-sol-7e-annee

> Produit par : Scientific Pedagogical QC (Étape 14 du workflow 14 étapes)
> Date : 2026-12-17
> Slug : composantes-du-sol-7e-annee
> Langue : ar (RTL) | Thème : Science Lab | Format : lesson-full

## 1. Décision finale

**Décision** : **مقبول** (validation conditionnelle mineure — voir §5, observations non bloquantes)

## 2. Scoring qualité (sur 100)

| Critère | Points obtenus | Points max | Justification (avec références scènes) |
|---------|---------------|------------|----------------------------------------|
| Exactitude scientifique | 24 / 25 | 25 | F01-F16 tous tracés au manuel pp.56-58 (S01-S17) ; −1 : coquille source « اماء » corrigée silencieusement (F15) — traçabilité OK mais mérite une note |
| Cohérence pédagogique | 19 / 20 | 20 | Problématique unique (S01→S17), progression simple→complexe, rappel actif S16 ; −1 : S02 annonce « cinq composants » alors que la vidéo en traite quatre familles (le 5ᵉ = les détecteurs, F16) — formulation à clarifier |
| Continuité narrative | 19 / 20 | 20 | Graphe acyclique, 17 scènes avec prerequisites, incoming_context complet (0 manquant) ; −1 : le Continuity Engine émet 16 avertissements « fade/fade » alors que les justifications existent (faux positifs du moteur, voir §5) |
| Correspondance narration/animation | 14 / 15 | 15 | Durées calculées par la formule studio (853 mots → 420.0 s) ; `voice.json` timé réel (18/18) ; −1 : alignement fin mot↔visuel non vérifié image par image (pas d'écoute humaine de l'échantillon) |
| Continuité visuelle | 9 / 10 | 10 | Couleurs de contenu constantes (minéral #8F5610, eau #9CCFD3), magenta réservé au changement, anti-slop respecté ; −1 : S09 — l'étiquette « البخار » reste légèrement proche du tube à son entrée |
| Qualité du rythme audiovisuel | 9 / 10 | 10 | Cadence 3-5 s, ease-out-expo/stagger 6/zoom ≤110 % ; −1 : S07 (fumée) et S11 (bulles) reposent sur des boucles de particules discrètes — acceptable mais surveiller à l'écoute |
| **TOTAL** | **94 / 100** | **100** | Seuil 90-100 = validation |

## 3. Seuils et décision

| Score | Statut | Action |
|-------|--------|--------|
| 90-100 | Validation | Vidéo prête pour export |
| 80-89 | Validation conditionnelle | Corrections mineures requises |
| < 80 | Révision obligatoire | Reprise des étapes concernées |

**Score obtenu** : 94 → **Validation** (avec observations mineures §5 à traiter avant publication, non bloquantes pour l'export).

## 4. Règle de rejet impératif

Aucune erreur scientifique majeure ou contradiction pédagogique fondamentale n'a été détectée → la vidéo n'est **pas** rejetée automatiquement.

## 5. Tableau des observations par scène

| Scène | Élément | Gravité | Description précise | Correction proposée |
|-------|---------|---------|---------------------|---------------------|
| S02 | Objectif « cinq composants » | Mineure | La vidéo traite 4 familles + les détecteurs ; l'objectif 1 de lesson.json dit « cinq » | Reformuler en « quatre familles et leurs détecteurs » au prochain rendu |
| S07 | Fumée noire | Mineure | Particules discrètes en boucle (cycle 150 f) | Acceptable ; vérifier à l'écoute que le cycle n'est pas perceptible |
| S09 | Tube à vapeur | Mineure | Étiquette « بخار الماء » proche du bas du tube à l'entrée | Décalage déjà appliqué (y=125 %) ; confirmer au rendu final |
| S11 | Bulles d'air ×11 | Mineure | Boucle de particules ; badge « زمن حقيقي ×1 » présent | OK (honnêteté style respectée) |
| S14/S15 | Formules | Info | Aucune valeur numérique (symboles verbaux) | Conforme à la traçabilité (F14/F15 sans chiffres inventés) |
| Moteur | `check_transitions_justified` | Info | Avertit « fade/fade sans justification » malgré `in/out_justification` présents (S02-S17) | Limitation connue du moteur (il ne lit que les `type`) — données conformes, à corriger dans `scripts/continuity_engine.py` |

## 6. Statistiques

- Scènes inspectées : 18 / 18
- Faits scientifiques tracés : 16 / 16 (F01-F16, confiance high)
- Transitions justifiées : 34 / 34 (in+out, données présentes ; le moteur en signale 16 à tort)
- Erreurs bloquantes : 0
- Avertissements validate.py : 0 (après enrichissement §14) ; Continuity Engine : 16 faux positifs documentés ci-dessus

## 7. Note pour le maitre d'ouvrage (humain)

Trois points à vérifier avant publication :

1. **Écouter l'échantillon vocal** `voice/S01.mp3` et `voice/S03.mp3` (ar-TN-ReemNeural) — approbation en attente (porte humaine n°3).
2. **Vérifier Δ durée voix vs storyboard** au muxage (chaque mp3 doit tenir dans la durée de sa scène ±0,5 s — `voice.json` est timé réel, à confirmer par ffprobe au rendu).
3. **Relire S14/S15** : les formules sont symboliques (aucun chiffre) — décider si un exemple chiffré doit être ajouté depuis le manuel avant publication.

---
*Généré par : Scientific Pedagogical QC — EDUAI Motion Studio v3.9*
*Statut : مقبول (94/100, validation)*
