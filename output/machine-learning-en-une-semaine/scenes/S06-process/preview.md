# S06 — Jour 2 — La descente de gradient

| الحقل | القيمة |
|---|---|
| النوع | process |
| المحرك | manim |
| الفصل | Jour 2 — La régression |
| لغة الدرس | fr |
| المدة | 30 ث (900 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |

## الوصف البصري
Courbe en U (fonction coût) avec un point qui descend pas à pas vers le minimum, flèche de pente et annotation du minimum global.

## ملاحظات الحركة
Courbe tracée graduellement ; point qui glisse selon le gradient avec easing spring ; flèche de pente qui s'oriente.

## النص على الشاشة
> Descente de gradient

المصطلحات الفرنسية: Descente de gradient, Modèle

## التعليق الصوتي
> La fonction coût, ou Loss, mesure l'erreur moyenne au carré entre la prédiction et la valeur attendue sur m points. La descente de gradient minimise cette erreur en avançant pas à pas dans la pente descendante. Chaque pas réduit légèrement l'erreur, jusqu'à atteindre le fond de la courbe. Dans l'exemple du livre, la vitesse d'apprentissage η vaut 1. C'est un randonneur dans le brouillard qui rejoint le fond de la vallée.

## العناصر
- مكوّنات: engines/manim/templates/process_scene.py
- أيقونات: —

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)

## ملاحظات التصدير v2.7
- الرمزان θ وη كانا يظهران مربعين أبيضين (Cairo/Tajawal لا تحملان الحروف اليونانية) — يُرسمان الآن بخط `Segoe UI` عبر ثابت محلي `FONT_SYMBOL`.
- بطاقة «η = 1» نُقلت إلى أعلى اليمين (كانت تغطي أصل المحاور)، والمفتاح إلى أسفل اليسار خارج المحاور والمنحنى، ونص المتنزه سطران تحت المحور (كان ثلاثة أسطر فوق سهم المحور).
- التصدير: `manim -qh --fps 30` (900 إطاراً، 30.000 ث) — النسخة القديمة بهوية v2.6 مؤرشفة في `render/archive/S06_old-v2.6-identity.mp4`.
