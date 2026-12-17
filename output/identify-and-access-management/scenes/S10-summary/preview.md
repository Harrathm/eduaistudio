# S10 — Summary map: five IAM essentials

| الحقل | القيمة |
|---|---|
| النوع | summary |
| المحرك | remotion |
| الفصل | بدون فصل |
| لغة الدرس | en |
| المدة | 49.5 ث (1485 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |
| اللوحة | 05 — عناصر التصميم: scoreCard (gabarit) |

## الوصف البصري
SummaryMap with five nodes: Identification to Authentication to Authorization to MFA to RBAC/least privilege to SSO; key terms appear under each node; the four misconception flags are crossed out.

## التصميم (design v2 — اللوحة 05)
> عناصر: scoreCard (gabarit)

Carte récapitulative claire sur navy : 2-3 points essentiels, chacun précédé d'une pastille Orange 100 à texte navy, chiffres clés en Orange 60. Apparition posée, une puce à la fois — le calme avant le CTA.

## ملاحظات الحركة
SummaryMap nodes fade in with 6-frame stagger; connecting lines draw with SmartArrow; cross-out marks pop on misconceptions.

## النص على الشاشة
> IAM essentials: identify, authenticate, authorize, MFA, least privilege, SSO

Terms: Identification, Authentication, Authorization, Multi-factor authentication (MFA), Principle of least privilege, Single sign-on (SSO)

## التعليق الصوتي
> Here is what to remember. IAM manages identity and access. Identification claims who you are. Authentication proves it. Authorization decides what you may do. Multi-factor authentication asks for two independent factors — something you know, have or are. Role-based access control grants permissions through roles. Least privilege means minimum access only. Single sign-on means one login at the identity provider for many services. The risks are weak or stolen credentials and excessive privileges; the fixes are MFA, access reviews and least privilege. Review who has access each term, and remove rights when a role changes.

## العناصر
- مكوّنات: SummaryMap, SmartArrow
- أيقونات: —

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)
