# S12 — Lyse de la cellule cible (3D)

| الحقل | القيمة |
|---|---|
| النوع | process |
| المحرك | blender |
| الفصل | Déroulement de la réponse immunitaire spécifique |
| لغة الدرس | fr |
| المدة | 22.0 ث (660 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |

## الوصف البصري
Volume 3D : cellule infectée en coupe (noyau et organites du builder cellule somatique) ; un LT cytotoxique sphérique s'approche ; des canaux de perforine s'ouvrent sur la membrane, des particules s'échappent et la cellule se vide.

## ملاحظات الحركة
build_somatic_cell(scale=1.2) comme cellule cible ; LT en sphère glassée issue du THEME ; animation des canaux par déplacement de cylindres ; random.seed fixe ; labels hors 3D, en couche Remotion.

## النص على الشاشة
> Perforine : des canaux mortels

المصطلحات الفرنسية: LTc, Perforine, Lyse, Cellule cible

## التعليق الصوتي
> Face à une cellule infectée, la RIMC déploie ses unités d'élite. Le LT cytotoxique reconnaît le peptide viral associé au HLA de classe I, puis s'y colle. Il libère la perforine qui polymérise et perce la membrane de canaux. L'eau et les enzymes protéolytiques s'engouffrent : la cellule cible se lyse.

## العناصر
- مكوّنات: —
- أيقونات: cell

## قائمة التحقق قبل status=final
- [x] نُفذ الوصف البصري كاملاً
- [x] المدة مطابقة ±0.5 ث
- [x] النص LTR ومحاذاته يسارية/وسطية
- [x] تباين ≥ 4.5:1
- [x] المعاينة تعمل (preview.png)
