# S02 — Hook : une machine peut-elle apprendre seule ?

| الحقل | القيمة |
|---|---|
| النوع | hook |
| المحرك | remotion |
| الفصل | بدون فصل |
| لغة الدرس | fr |
| المدة | 31.0 ث (930 إطاراً) |
| الانتقال | fade ← في / slide ← خارج |
| اللوحة | 02 — عناصر التصميم: badgePanel · characters · chatBubbles · chipRow |

## الوصف البصري
Fond navy #0D1B2A. Question au centre en Playfair Display orange #FF6B2B : « Une machine peut-elle apprendre seule ? ». Trois icônes apparaissent en cascade sous la question : une bulle de dialogue (assistant conversationnel), une voiture, un damier de jeu de dames. Un bandeau surface #1A2E4A apparaît ensuite avec le texte « La réponse : Machine Learning », et le repère « 1959 » s'affiche en CounterStat à droite du damier.

## التصميم (design v2 — اللوحة 02)
> عناصر: badgePanel · characters · chatBubbles · chipRow

Colonne centrale : badge Programme Officiel (fanion) → question de l'élève en très grand blanc soulignée Orange 100 → chiffre clé Orange 60. Duo enseignante-élève en cluster latéral, bulle du tuteur IA en réponse. Rangée de puces annonçant le contenu, stagger 6 images.

## ملاحظات الحركة
AnimatedTitle pour la question (slide-up, ease-out-expo). Icônes Icon en stagger 6 frames. Bandeau réponse en fondu à 3 s. CounterStat 1959 en 24 frames, easing ease-out-expo, sans glow.

## النص على الشاشة
> Une machine peut-elle apprendre seule ?

المصطلحات الفرنسية: Machine Learning, Apprentissage automatique

## التعليق الصوتي
> Une voiture peut-elle apprendre à freiner seule ? Comment un assistant répond-il sans qu'on code chaque phrase ? La réponse tient en deux mots : machine learning. En 1959, Arthur Samuel fait déjà apprendre à un programme le jeu de dames. La machine n'exécute plus seulement des règles : elle tire des régularités de ses exemples. Dans cette vidéo, vous posez les fondations : les trois grandes familles, puis la classification et la régression.

## العناصر
- مكوّنات: AnimatedTitle, CounterStat
- أيقونات: chat, car, checkerboard

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)
