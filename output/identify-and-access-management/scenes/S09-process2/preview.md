# S09 — Identity provider and SSO: one login, many services

| الحقل | القيمة |
|---|---|
| النوع | process |
| المحرك | remotion |
| الفصل | Identity provider and single sign-on (SSO) |
| لغة الدرس | en |
| المدة | 46.0 ث (1380 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |
| اللوحة | 04 — عناصر التصميم: flowArrow · isometricCutaway (géologie) · microscope · dnaHelix (génétique) |

## الوصف البصري
User logs in once at a central identity provider and receives a token; the same token opens the doors of several connected service apps (learning portal, library, gradebook, mailbox); arrow flow User to IdP to token to services.

## التصميم (design v2 — اللوحة 04)
> عناصر: flowArrow · isometricCutaway (géologie) · microscope · dnaHelix (génétique)

Le mécanisme se déroule en 3-5 étapes reliées par flèches courbes tracées à la voix ; chaque étape = un nœud Orange 100 numéroté ; la coupe isométrique ou la loupe révèle l'échelle du phénomène. Coupes toutes les 3-5 s, zoom ≤ 110 %. Le plan 3D (si présent) vit ici — un seul Blender max.

## ملاحظات الحركة
SmartArrow flow User to IdP to token to Service A/B/C; tokens fade between apps; 6-frame stagger; ease-out-expo.

## النص على الشاشة
> SSO: log in once at the IdP, access many services

Terms: Identity provider (IdP), Single sign-on (SSO)

## التعليق الصوتي
> Single sign-on, or SSO, lets you log in once at a trusted identity provider and reach several services without signing in again. The identity provider authenticates you and issues a token. Each service accepts that token as proof, so you are not asked for your password everywhere. In practice, the user opens the learning portal, is redirected to the identity provider, logs in there, and returns with a token that opens the library, the gradebook and the mailbox in one go. SSO cuts password reuse and improves security. One strong gateway replaces many weak ones, and session timeouts limit how long a stolen token stays valid for users.

## العناصر
- مكوّنات: SmartArrow
- أيقونات: token, portal

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)
