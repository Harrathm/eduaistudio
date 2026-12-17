# S06 — MFA in action: password plus one-time code

| الحقل | القيمة |
|---|---|
| النوع | process |
| المحرك | remotion |
| الفصل | Authentication factors and multi-factor authentication (MFA) |
| لغة الدرس | en |
| المدة | 44.0 ث (1320 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |
| اللوحة | 04 — عناصر التصميم: flowArrow · isometricCutaway (géologie) · microscope · dnaHelix (génétique) |

## الوصف البصري
Login flow: username and password entered, phone shows a one-time code, code entered, green check grants access; red X if the code is missing or wrong; the OTP expires after thirty seconds.

## التصميم (design v2 — اللوحة 04)
> عناصر: flowArrow · isometricCutaway (géologie) · microscope · dnaHelix (génétique)

Le mécanisme se déroule en 3-5 étapes reliées par flèches courbes tracées à la voix ; chaque étape = un nœud Orange 100 numéroté ; la coupe isométrique ou la loupe révèle l'échelle du phénomène. Coupes toutes les 3-5 s, zoom ≤ 110 %. Le plan 3D (si présent) vit ici — un seul Blender max.

## ملاحظات الحركة
SmartArrow draws the flow form to phone to form to check; process-style sequencing in Remotion; 6-frame stagger between steps.

## النص على الشاشة
> Two independent factors block stolen passwords

Terms: One-time code

## التعليق الصوتي
> Watch MFA in action. The user types a username and password — factor one, something they know. The system then asks for a second factor: a one-time code shown on their phone. The user enters the code within the time limit. Only when both factors succeed is access granted. If the phone code is missing or wrong, the door stays closed, even with a correct password. The code expires after thirty seconds, so a stolen code is quickly useless for an attacker. The two factors travel through different channels — your computer and your phone — which is why stealing one factor is never enough every single time.

## العناصر
- مكوّنات: SmartArrow
- أيقونات: login-form, phone

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)
