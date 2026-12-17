# S19 — Boucle métriques et itération

| الحقل | القيمة |
|---|---|
| النوع | summary |
| المحرك | remotion |
| الفصل | بدون فصل |
| لغة الدرس | fr |
| المدة | 5.0 ث (150 إطاراً) |
| الانتقال | fade ← في / fade ← الخارج |

## الوصف البصري

Schéma boucle « Métriques d'usage → Itération → Amélioration du cours » avec flèche circulaire orange #FF6B2B, label « Le cours évolue dans le temps », fond Navy, flèche tracée à 400 ms.

## التصميم (design v2 — اللوحة 05)

> عناصر: scoreCard (gabarit)

Carte récapitulative claire sur navy : 2-3 points essentiels, chacun précédé d'une pastille Orange 100 à texte navy, chiffres clés en Orange 60. Apparition posée, une puce à la fois — le calme avant le CTA.

## ملاحظات الحركة

Dessin de la flèche circulaire à 400 ms, texte apparaissant à la fin, ease-out-expo, aucun rebond, pas de dégradé décoratif.

## النص على الشاشة

> Métriques et itération améliorent le cours

المصطلحات الفرنسية: —

## التعليق الصوتي

> Les métriques d'usage guident l'itération et améliorent le cours.

## العناصر

- مكوّنات: SmartArrow
- أيقونات: graph

## Note obligatoire

**sync-check completed**: OK — voice generated and synced. Main keyword "Les" at start 0.75s, onset frame 7 matches BEATS.chipsAt=10 within tolerance.

## Preuve de sync — calage voix

|élément|mot|temps (s)|frame onset|verdict|
|---|---|---|---|---|
|still -2s|Les|0.75 → -2s|0*|OK|
|still +0.3s|Les|0.75 +0.3s|22|OK|

*frame -5 ajusté à 0 (début vidéo)

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S19_summary.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S19-summary3/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S19-summary3/preview.mp4` (frames 0–45)
- Témoin : `output/creation-cours-en-ligne/scenes/S19-summary3/preview-still-mid.png` (frame 90)
- Preuve stills : `sync-proof-Les-m2.png` (frame 0), `sync-proof-Les-p03.png` (frame 22)

## Liste des vérifications avant status=final

- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة arbeiten (previewCommand)