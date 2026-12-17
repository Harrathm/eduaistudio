# S01 — Hook : 46 chromosomes par cellule

| الحقل | القيمة |
|---|---|
| النوع | intro |
| المحرك | remotion |
| الفصل | بدون فصل |
| لغة الدرس | fr |
| المدة | 11.5 ث (345 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |

## الوصف البصري
Fond laboratoire EDUAI, titre du lesson qui apparaît avec un rebond, puis un grand compteur s'arrête sur « 46 » à côté d'une icône cellule qui pulse ; une barre souligne « 2n = 46 » en bas de l'écran.

## ملاحظات الحركة
AnimatedTitle en entrée avec spring, puis CounterStat jusqu'à 46 après 30 frames, icône cellule avec effet de pulsation secondaire, fade out propre en fin de scène.

## النص على الشاشة
> 2n = 46 : chaque cellule garde ses 46 chromosomes

المصطلحات الفرنسية: Chromosome, Mitose

## التعليق الصوتي
> Saviez-vous que chaque cellule de votre corps porte 46 chromosomes, et que la mitose les conserve à chaque division ? Découvrez le moteur de cette multiplication.

## العناصر
- مكوّنات: AnimatedTitle, CounterStat
- أيقونات: cell

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)
