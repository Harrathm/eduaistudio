# S06 — Prophase et métaphase

| الحقل | القيمة |
|---|---|
| النوع | process |
| المحرك | manim |
| الفصل | Les quatre phases de la mitose |
| لغة الدرس | fr |
| المدة | 44.5 ث (1335 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |

## الوصف البصري
Quatre panneaux chronologiques de gauche à droite : condensation de la chromatine, enveloppe nucléaire qui se fragmente, alignement des chromosomes sur la plaque équatoriale, attache des fibres du fuseau aux centromères.

## ملاحظات الحركة
Template process_scene.py : LaggedStart des cellules puis des flèches et étiquettes ; Circumscribe sur la métaphase au moment de l'alignement sur la plaque équatoriale.

## النص على الشاشة
> Prophase et métaphase : condensation, puis alignement

المصطلحات الفرنسية: Prophase, Métaphase, Plaque équatoriale

## التعليق الصوتي
> Première phase, la prophase : la chromatine se condense en chromosomes visibles, chacun formé de deux chromatides sœurs reliées au centromère. L'enveloppe nucléaire se fragmente et disparaît, tandis que le fuseau mitotique commence à se former entre les deux pôles. Deuxième phase, la métaphase : les chromosomes s'alignent sur la plaque équatoriale, ligne imaginaire au centre de la cellule, et les fibres du fuseau s'attachent solidement à chaque centromère, prêts pour la séparation. Chaque chromosome occupe sa place sur la plaque équatoriale. À la fin de la métaphase, tous les centromères sont attachés et la cellule vérifie cet alignement avant de passer à l'anaphase : un point de contrôle essentiel.

## العناصر
- مكوّنات: engines/manim/templates/process_scene.py
- أيقونات: dna

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)
