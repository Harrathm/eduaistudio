# S04 — Authentication vs. authorization — separate steps

| الحقل | القيمة |
|---|---|
| النوع | comparison |
| المحرك | remotion |
| الفصل | Foundations: identity, authentication, authorization |
| لغة الدرس | en |
| المدة | 53.0 ث (1590 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |
| اللوحة | 04 — عناصر التصميم: flowArrow · isometricCutaway (géologie) · microscope · dnaHelix (génétique) |

## الوصف البصري
ComparisonSplit: left panel 'Authentication — prove who you are' with password and fingerprint icons; right panel 'Authorization — what you may access' with folder and door icons; checklist marks the misconception 'not the same step' and the student/teacher access example.

## التصميم (design v2 — اللوحة 04)
> عناصر: flowArrow · isometricCutaway (géologie) · microscope · dnaHelix (génétique)

Le mécanisme se déroule en 3-5 étapes reliées par flèches courbes tracées à la voix ; chaque étape = un nœud Orange 100 numéroté ; la coupe isométrique ou la loupe révèle l'échelle du phénomène. Coupes toutes les 3-5 s, zoom ≤ 110 %. Le plan 3D (si présent) vit ici — un seul Blender max.

## ملاحظات الحركة
Panels slide in; icons pop with 6-frame stagger; checkmarks animate; cut cadence respected inside panels.

## النص على الشاشة
> Prove who you are — then check what you may do

Terms: Authentication, Authorization

## التعليق الصوتي
> Authentication and authorization are often confused, but they are distinct steps. Authentication proves who you are — with a password, a token, or a fingerprint. Authorization then decides what you may access: a student may read a course, while a teacher may edit it. One step verifies identity; the next grants permission. Skipping authorization after authentication is a security gap. A badge at the gate proves identity; a keycard opens only specific doors. A student reads a course but cannot edit it; a teacher edits; an administrator manages users. Excessive privileges amplify mistakes and compromised-account damage every time. Remove rights when a role changes — no exceptions, no delays.

## العناصر
- مكوّنات: ComparisonSplit
- أيقونات: badge, keycard

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)
