# S02 — L'énigme : un organe hors du corps

| الحقل | القيمة |
|---|---|
| النوع | hook |
| المحرك | remotion |
| الفصل | بدون فصل |
| لغة الدرس | fr |
| المدة | 11.5 ث (345 إطاراً) |
| الانتقال | fade ← في / none ← خارج |
| اللوحة | 02 — عناصر التصميم: badgePanel · characters · chatBubbles · chipRow |

## الوصف البصري
Écran navy opaque. À gauche, trois panneaux navy clair #1A2E4A à filet orange 3 px s'empilent : « 2 testicules », « 4 voies spermatiques », « 3 glandes annexes », en Inter 44 crème avec le chiffre en orange 60. À droite, un pictogramme testis crème dans un anneau orange fin, sans lueur. La question occupe le centre droit en Playfair 72 orange : « Que produit chaque pièce ? ». Les trois blocs sont reliés au pictogramme par un trait fin qui pointe vers la droite (sens LTR).

## التصميم (design v2 — اللوحة 02)
> عناصر: badgePanel · characters · chatBubbles · chipRow

Colonne centrale : badge Programme Officiel (fanion) → question de l'élève en très grand blanc soulignée Orange 100 → chiffre clé Orange 60. Duo enseignante-élève en cluster latéral, bulle du tuteur IA en réponse. Rangée de puces annonçant le contenu, stagger 6 images.

## ملاحظات الحركة
ease-out-expo ; pictogramme en premier (10 images), puis les trois panneaux en stagger 6 images ; la question monte de 24 px en 12 images ; coupe interne à 4 s avec zoom 105 % sur le pictogramme ; coupe interne à 8 s : les chiffres passent en gras, filets orange épaissis. Aucun rebond.

## النص على الشاشة
> Deux testicules, quatre voies, trois glandes. Que produit chaque pièce ?

المصطلحات الفرنسية: Testicule, Voies spermatiques, Glande annexe

## التعليق الصوتي
> Un organe produit des gamètes et une hormone, hors du corps. Voilà une énigme. Deux testicules, quatre voies, trois glandes. Que produit chaque pièce ?

## العناصر
- مكوّنات: KineticText, SmartArrow
- أيقونات: testis

## قائمة التحقق قبل status=final
- [x] نُفذ الوصف البصري كاملاً
- [x] المدة مطابقة ±0.5 ث
- [x] النص LTR ومحاذاته يسارية/وسطية
- [x] تباين ≥ 4.5:1
- [x] المعاينة تعمل (previewCommand)
