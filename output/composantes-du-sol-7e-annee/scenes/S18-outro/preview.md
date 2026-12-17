# S18 — الخاتمة والدعوة للاشتراك

| الحقل | القيمة |
|---|---|
| النوع | outro |
| المحرك | remotion |
| الفصل | بدون فصل |
| لغة الدرس | ar |
| المدة | 9.5 ث (285 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |
| اللوحة | 06 — عناصر التصميم: ctaPill · characters|mascot · tabletDashboard · footerBand |

## الوصف البصري
LabShell هادئ: شعار EDUAI Learning في المنتصف، وتحته زر اشتراك برتقالي بعقدة CTA واحدة واضحة وبطاقة صغيرة «الدرس القادم: خصائص التربة واستغلالها». أسفل الشاشة شريط سفلي صغير: علوم الحياة والأرض — السنة السابعة أساسي.

## التصميم (design v2 — اللوحة 06)
> عناصر: ctaPill · characters|mascot · tabletDashboard · footerBand

Retour sobre : logo blanc complet + rappel chapitre/niveau ; la preuve de valeur (tablette notée ou mascotte) en appui discret ; l'unique pastille CTA Orange 100 « Abonne-toi » à texte navy ; bandeau de pied calligraphié علوم الحياة والأرض + icônes plateforme + URL. Fondu propre, arrêt net.

## ملاحظات الحركة
ظهور الشعار بهدوء ease-out-expo؛ بطاقة الدرس القادم تدخل متأخرة بتتابع 6 إطارات؛ إيقاف نظيف بلا نبض ولا توهج؛ تلاشي ختامي قصير.

## النص على الشاشة
> اشترك… الدرس القادم قريباً

المصطلحات الفرنسية: —

## التعليق الصوتي
> بهذا فككنا مزيج التربة عنصرا عنصرا. راجع الكاشفات الستة، واشترك في EDUAI Learning. نلتقي في الدرس الموالي.

## العناصر
- مكوّنات: LabShell, EndCard
- أيقونات: —

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص RTL ومحاذاته يمينية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)


## البناء المنجز (Science Lab, RTL)
- التركيب: `composantes-du-sol-s18-outro` — لقطة معاينة: `preview.png` في هذا المجلد.
- مراجعة بصرية يدوية للقطة الإطار-الخاتمة: اتجاه عربي RTL سليم، magenta للعنصر المتغير فقط، لا تدرجات/توهج/ظلال.
- يُراجع مع التعليق الصوتي عند مرحلة المراجعة العلمية (توافق التوقيتات مع voice.json لاحقًا).
