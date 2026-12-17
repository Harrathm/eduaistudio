# S08 — Knowledge check

| الحقل | القيمة |
|---|---|
| النوع | quiz |
| المحرك | remotion |
| الفصل | بدون فصل |
| لغة الدرس | en |
| المدة | 33.0 ث (990 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |
| اللوحة | 04 — عناصر التصميم: flowArrow · isometricCutaway (géologie) · microscope · dnaHelix (génétique) |

## الوصف البصري
QuizCard: question 'Which step answers what may you do?' with options A authentication, B authorization, C identification, D single sign-on; answer B is revealed after a pause with a one-line justification.

## التصميم (design v2 — اللوحة 04)
> عناصر: flowArrow · isometricCutaway (géologie) · microscope · dnaHelix (génétique)

Le mécanisme se déroule en 3-5 étapes reliées par flèches courbes tracées à la voix ; chaque étape = un nœud Orange 100 numéroté ; la coupe isométrique ou la loupe révèle l'échelle du phénomène. Coupes toutes les 3-5 s, zoom ≤ 110 %. Le plan 3D (si présent) vit ici — un seul Blender max.

## ملاحظات الحركة
QuizCard component; options fade in with stagger; answer reveal pops on the pause; no auto-advance.

## النص على الشاشة
> Quiz: which step answers 'what may you do?'

Terms: Authentication, Authorization, Identification, Single sign-on (SSO)

## التعليق الصوتي
> Knowledge check. Which step answers the question 'what may you do?' Is it A: authentication, B: authorization, C: identification, or D: single sign-on? Take a moment — the answer comes after the pause. The correct answer is B: authorization. Authentication proves who you are; authorization decides what you may do. They are separate steps, checked in order, every time, for every user.

## العناصر
- مكوّنات: QuizCard
- أيقونات: —

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)
