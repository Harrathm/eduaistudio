# S01 — افتتاحية: حفنة تراب واحدة؟

| الحقل | القيمة |
|---|---|
| النوع | intro |
| المحرك | remotion |
| الفصل | مكونات التربة ومصادرها |
| لغة الدرس | ar |
| المدة | 11.0 ث (330 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |
| اللوحة | 01 — عناصر التصميم: circuit · hexLattice · dnaHelix (option génétique) |

## الوصف البصري
LabShell فاتح Science Lab: حفنة تربة كبيرة في وسط المنصة، بأسلوب مخطط نظيف؛ تظهر أربعة أسهم قائدة LeaderLabel فارغة حولها بانتظار العناصر، تنتظر ملؤها تباعًا في المشهد الموالي. عنوان الدرس «مكونات التربة وخصائصها» أسفل المنصة بمحاذاة يمينية RTL.

## التصميم (design v2 — اللوحة 01)
> عناصر: circuit · hexLattice · dnaHelix (option génétique)

Navy 100 à plat + trame hexagonale 8 % qui s'estompe ; le circuit s'allume nœud par nœud vers le mortier ; EDUAI Learning posé sans halo ni pulsation (AI en Cormorant Garamond Italic Orange 100). ≤ 90 images, rien d'autre.

## ملاحظات الحركة
AnimatedTitle (بديل LabShell المخصص للعناوين) بظهور ease-out-expo؛ خطوط Teacher label فارغة تُرسم في 9 إطارات ثم تتلاشى عند قطع المشهد؛ لا تدرج ولا توهج ولا ظل.

## النص على الشاشة
> حفنة تراب… مزيج من عناصر متعددة

المصطلحات الفرنسية: Le sol

## التعليق الصوتي
> انظر إلى حفنة التراب بين يديك. هل هي صخر مفتّت؟ في الحقيقة، التربة (Le sol) مزيج من عناصر متعددة. اكتشفها معنا!

## العناصر
- مكوّنات: LabShell, LeaderLabel, AnimatedTitle
- أيقونات: —

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص RTL ومحاذاته يمينية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)


## البناء المنجز (Science Lab, RTL)
- التركيب: `composantes-du-sol-s01-intro` — لقطة معاينة: `preview.png` في هذا المجلد.
- مراجعة بصرية يدوية للقطة الإطار-الخاتمة: اتجاه عربي RTL سليم، magenta للعنصر المتغير فقط، لا تدرجات/توهج/ظلال.
- يُراجع مع التعليق الصوتي عند مرحلة المراجعة العلمية (توافق التوقيتات مع voice.json لاحقًا).
