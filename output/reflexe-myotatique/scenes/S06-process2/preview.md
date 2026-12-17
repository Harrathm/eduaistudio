# S06 — قوس المنعكس العضلي

| الحقل | القيمة |
|---|---|
| النوع | process |
| المحرك | manim |
| الفصل | Récepteurs et nerfs du parcours |
| لغة الدرس | fr |
| المدة | 44.5 ث (1335 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |

## الوصف البصري
تسلسل متتابع من اليمين إلى اليسار: تمدد العضلة → حامل المستقبل في المغزل → العصبون الحسي Ia → المشبك في القرن الظهرية → العصبون المحرك في القرن البطنية → الوصلة العصبية العضلية → الانقباض.

## ملاحظات الحركة
قالب process_scene.py: الخلايا تظهر بتتابع ثم الأسهم ثم التسميات؛ Circumscribe على المشبك لحظة التأكيد على monosynaptique.

## النص على الشاشة
> Arc réflexe : Ia → moelle → moteur → muscle

المصطلحات الفرنسية: Arc réflexe, Potentiel de récepteur

## التعليق الصوتي
> Suivons le message nerveux pas à pas. Le muscle s'étire sous le coup du marteau. Le fuseau neuromusculaire détecte cet étalement et émet un potentiel de récepteur, proportionnel à l'intensité de l'étirement. Ce signal voyage dans le neurone sensitif Ia jusqu'au ganglion de la racine dorsale. Arrivé dans la moelle épinière, ce neurone fait synapse directement sur le neurone moteur de la cornée ventrale : c'est un réflexe monosynaptique. L'influx descend alors jusqu'à la jonction neuromusculaire, où le muscle se contracte. Tout ce parcours reste spinal, sans passer par le cerveau. La rapidité de cette réponse explique son rôle protecteur. La synapse directe rend le réflexe rapide.

## العناصر
- مكوّنات: engines/manim/templates/process_scene.py
- أيقونات: —

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)
