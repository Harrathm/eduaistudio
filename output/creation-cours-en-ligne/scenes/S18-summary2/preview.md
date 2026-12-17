# S18 — Synthèse : objectifs, accès, droits

| الحقل | القيمة |
|---|---|
| النوع | summary |
| المحرك | remotion |
| الفصل | بدون فصل |
| لغة الدرس | fr |
| المدة | 5.0 ث (150 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |
| اللوحة | 05 — عناصر التصميم: scoreCard (gabarit) |

## الوصف البصري
Quatre badges « Objectifs clairs », « Séquençage rigoureux », « Accessibilité », « Droit d'auteur respecté » sur fond Navy, texte crème, badges orange 100 avec texte Navy 100 (contraste net), aucun halo.

## التصميم (design v2 — اللوحة 05)
> عناصر: scoreCard (gabarit)

Carte récapitulative claire sur navy : 2-3 points essentiels, chacun précédé d'une pastille Orange 100 à texte navy, chiffres clés en Orange 60. Apparition posée, une puce à la fois — le calme avant le CTA.

## ملاحظات الحركة
Apparition des badges l'un après l'autre avec décalage 6 images, ease-out-expo, aucun effet élastique, lecture LTR.

## النص على الشاشة
> Objectifs clairs, accessibilité, droits respectés

المصطلحات الفرنسية: —

## التعليق الصوتي
> Objectifs clairs, séquençage rigoureux, accessibilité et droit d'auteur respectés.

## العناصر
- مكوّنات: ChipRow
- أيقونات: —

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)

## Note obligatoire

**sync-check completed**: recalé (amendement du 15/12) — durée portée de 5,0 à 5,5 s (audio réel 6,24 s, dernier mot « respectés » terminé à 5,490 s < 5,5 s) et pastilles recalées sur les mots via `delays` ChipRow : Objectifs 10, séquençage 38, accessibilité 76, droit 106.

## Preuve de sync — recalage audio

|élément|mot|temps (s)|frame onset|verdict|
|---|---|---|---|---|
|still -2s|Objectifs|0.75 → -2s|0*|recalé|
|still +0.3s|Objectifs|0.75 +0.3s|32|recalé|
|still +0.3s|séquençage|1.77 +0.3s|62|recalé|
|still -2s|accessibilité|3.03 → -2s|31|recalé|
|still +0.3s|accessibilité|3.03 +0.3s|100|recalé|
|still -2s|droit|4.05 → -2s|61|recalé|
|still +0.3s|droit|4.05 +0.3s|130|recalé|

*frame -37 ajusté à 0 (début vidéo)

## liste des stills générés

- `sync-proof-Objectifs-m2.png` (frame 0, à 0.75s − 2s, début vidéo)
- `sync-proof-Objectifs-p03.png` (frame 32, à 0.75s + 0.3s)
- `sync-proof-sequencage-p03.png` (frame 62), `sync-proof-accessibilite-m2.png` (frame 31), `sync-proof-accessibilite-p03.png` (frame 100), `sync-proof-droit-m2.png` (frame 61), `sync-proof-droit-p03.png` (frame 130)

## Fichiers associés

- Code : `engines/remotion2d/src/scenes/creation-cours-en-ligne/S18_summary.tsx`
- Données : `output/creation-cours-en-ligne/scenes/S18-summary2/scene.json`
- Aperçu : `output/creation-cours-en-ligne/scenes/S18-summary2/preview.mp4` (frames 0–45)
- Témoin : `output/creation-cours-en-ligne/scenes/S18-summary2/preview-still-mid.png` (frame 75)
- Preuve stills : `sync-proof-Objectifs-m2.png`, `sync-proof-Objectifs-p03.png`
