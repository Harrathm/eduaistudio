# S07 — RBAC and least privilege: minimum keys

| الحقل | القيمة |
|---|---|
| النوع | comparison |
| المحرك | remotion |
| الفصل | Authorization models: RBAC and least privilege |
| لغة الدرس | en |
| المدة | 48.0 ث (1440 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |
| اللوحة | 04 — عناصر التصميم: flowArrow · isometricCutaway (géologie) · microscope · dnaHelix (génétique) |

## الوصف البصري
Role-based keyring with admin, teacher and student roles; a slider removes unnecessary keys until only the minimum set remains; checklist refutes the claim that admin rights for all cause no harm.

## التصميم (design v2 — اللوحة 04)
> عناصر: flowArrow · isometricCutaway (géologie) · microscope · dnaHelix (génétique)

Le mécanisme se déroule en 3-5 étapes reliées par flèches courbes tracées à la voix ; chaque étape = un nœud Orange 100 numéroté ; la coupe isométrique ou la loupe révèle l'échelle du phénomène. Coupes toutes les 3-5 s, zoom ≤ 110 %. Le plan 3D (si présent) vit ici — un seul Blender max.

## ملاحظات الحركة
ComparisonSplit panels; keyring icons pop with stagger; slider animates with ease-out-expo; keys drop out one by one.

## النص على الشاشة
> Least privilege: only the access needed for the task

Terms: Role-based access control (RBAC), Principle of least privilege

## التعليق الصوتي
> Role-based access control, or RBAC, assigns permissions to roles, not to individuals. A student, a teacher and an administrator each hold a different role, and receive only the permissions that role needs. The principle of least privilege goes further: grant each user or process only the minimum access required for its legitimate tasks, and nothing more. Giving everyone administrator rights makes nothing easier — it amplifies mistakes and the damage of a compromised account. Permissions travel with the role. When roles change, access changes with it — no edits, no privileges. Review access rights each term to keep them aligned with each role and nothing beyond that role.

## العناصر
- مكوّنات: ComparisonSplit
- أيقونات: keyring

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)
