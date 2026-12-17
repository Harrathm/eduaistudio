# S13 — التربة الطينية: مثال مفصل

| الحقل | القيمة |
|---|---|
| النوع | concept |
| المحرك | remotion |
| الفصل | أنواع التربة ونفاذيتها واستباقيتها |
| لغة الدرس | ar |
| المدة | 28.5 ث (855 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |
| اللوحة | 03 — عناصر التصميم: vignetteInset · leaderLine · lowerThird · chipRow (vocabulaire) |

## الوصف البصري
تكبير على حبيبات طينية صغيرة متراصة بشدة بلا فراغات تقريبًا، بجانبها قمع به تربة طينية يُسكب عليه ماء فيبطأ مروره. شريطا قياس صغيران أسفل الصورة: «نفاذية ضعيفة» و«استباقية عالية»، وLeaderLabel باسم التربة الطينية مع magenta على التراص لحظة ذكره.

## التصميم (design v2 — اللوحة 03)
> عناصر: vignetteInset · leaderLine · lowerThird · chipRow (vocabulaire)

Lower third Navy 85 à filet orange, puis médaillon d'écosystème tunisien (oasis) ou document réel cadré ; le schéma principal s'annote par étiquettes à filet — chaque nouveau terme = une ancre Orange 100 + puce de vocabulaire. Le contexte s'ancre en Tunisie.

## ملاحظات الحركة
تكبير تدريجي ≤ 110٪ على التراص؛ نفاذ الماء في القمع بطيء ومتقطع بخطى واضحة؛ ظهور شريطي القياس واحدًا تلو الآخر مع التعليق؛ لا جسيمات ولا توهج.

## النص على الشاشة
> حبيبات صغيرة متراصة… تربة صعبة الاستغلال

المصطلحات الفرنسية: Le sol argileux, La perméabilité, La capacité de rétention en eau

## التعليق الصوتي
> خذ التربة الطينية (Le sol argileux) مثالا. تتكون من حبيبات صغيرة متراصة بشدة، فتصبح مسامها ضيقة جدا. يعطيها ذلك نفاذية (La perméabilité) ضعيفة، لأن الماء يمر ببطء عبر مسامها. وفي المقابل تكون استباقيتها (La capacité de rétention en eau) عالية، لأن الماء يبقى محتبسا فيها. لذلك تعد تربة صعبة الاستغلال. ولذلك يصعب حرثها واستغلالها في الزراعة رغم غنى مكوناتها.

## العناصر
- مكوّنات: LabShell, LeaderLabel, MeasurementCallout
- أيقونات: —

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص RTL ومحاذاته يمينية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)


## البناء المنجز (Science Lab, RTL)
- التركيب: `composantes-du-sol-s13-concept` — لقطة معاينة: `preview.png` في هذا المجلد.
- مراجعة بصرية يدوية للقطة الإطار-الخاتمة: اتجاه عربي RTL سليم، magenta للعنصر المتغير فقط، لا تدرجات/توهج/ظلال.
- يُراجع مع التعليق الصوتي عند مرحلة المراجعة العلمية (توافق التوقيتات مع voice.json لاحقًا).
