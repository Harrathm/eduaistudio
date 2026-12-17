# S01 — Hook: 90% of breaches start with stolen credentials

| الحقل | القيمة |
|---|---|
| النوع | hook |
| المحرك | remotion |
| الفصل | بدون فصل |
| لغة الدرس | en |
| المدة | 10.0 ث (300 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |
| اللوحة | 02 — عناصر التصميم: badgePanel · characters · chatBubbles · chipRow |

## الوصف البصري
Cold open on navy #0D1B2A background: an orange #FF6B2B shield pulses center-screen while a large counter counts 0 to 90% with the label 'of breaches start with stolen credentials'; EDUAI Learning logotype bottom-right; kinetic title 'Identity and Access Management — who are you, and what may you do?' fades in.

## التصميم (design v2 — اللوحة 02)
> عناصر: badgePanel · characters · chatBubbles · chipRow

Colonne centrale : badge Programme Officiel (fanion) → question de l'élève en très grand blanc soulignée Orange 100 → chiffre clé Orange 60. Duo enseignante-élève en cluster latéral, bulle du tuteur IA en réponse. Rangée de puces annonçant le contenu, stagger 6 images.

## ملاحظات الحركة
AnimatedTitle spring entrance; CounterStat counts up over about 60 frames; shield pulses with a slow sine ease; first cut respects the 3-5 s cadence; no glow transitions per brand rules.

## النص على الشاشة
> 90% of breaches start with stolen credentials

Terms: —

## التعليق الصوتي
> Ninety percent of breaches today start with stolen credentials. Who are you — and what exactly are you allowed to do in any system at all?

## العناصر
- مكوّنات: AnimatedTitle, CounterStat
- أيقونات: shield

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)
