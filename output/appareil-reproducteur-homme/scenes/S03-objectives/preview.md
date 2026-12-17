# S03 — Carte des objectifs

| الحقل | القيمة |
|---|---|
| النوع | objectives |
| المحرك | remotion |
| الفصل | بدون فصل |
| لغة الدرس | fr |
| المدة | 15.0 ث (450 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |
| اللوحة | 02 — عناصر التصميم: badgePanel · characters · chatBubbles · chipRow |

## الوصف البصري
Titre « Objectifs » en Playfair orange, filet crème 2 px en dessous. Trois lignes Inter 44 crème s'affichent l'une après l'autre, chacune précédée d'une pastille carrée orange pleine : « Nommer les organes internes et externes », « Décrire le testicule : albuginée, lobules, tubules », « Distinguer Sertoli et Leydig ». À droite, vignette crème encadrée d'un filet orange : coupe de testicule. Fond navy opaque, pas de dégradé, pas de halo.

## التصميم (design v2 — اللوحة 02)
> عناصر: badgePanel · characters · chatBubbles · chipRow

Colonne centrale : badge Programme Officiel (fanion) → question de l'élève en très grand blanc soulignée Orange 100 → chiffre clé Orange 60. Duo enseignante-élève en cluster latéral, bulle du tuteur IA en réponse. Rangée de puces annonçant le contenu, stagger 6 images.

## ملاحظات الحركة
stagger 6 images entre les lignes, ease-out-expo ; vignette en fondu 12 images ; coupes internes à 0 s, 5 s et 10 s sur chaque ligne ; les pastilles se remplissent en 6 images ; sortie en fondu 8 images.

## النص على الشاشة
> Nommer — Décrire le testicule — Distinguer Sertoli et Leydig

المصطلحات الفرنسية: Albuginée, Lobule testiculaire, Tubule séminifère, Cellule de Sertoli, Cellule de Leydig

## التعليق الصوتي
> À la fin de cette leçon, tu sauras nommer les organes internes et externes. Tu décriras l'organisation du testicule, de l'albuginée au tubule séminifère. Tu distingueras les cellules de Sertoli des cellules de Leydig.

## العناصر
- مكوّنات: AnimatedTitle, DiagramLabel
- أيقونات: testis

## قائمة التحقق قبل status=final
- [x] نُفذ الوصف البصري كاملاً
- [x] المدة مطابقة ±0.5 ث
- [x] النص LTR ومحاذاته يسارية/وسطية
- [x] تباين ≥ 4.5:1
- [x] المعاينة تعمل (previewCommand)
