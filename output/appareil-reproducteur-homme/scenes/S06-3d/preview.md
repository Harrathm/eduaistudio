# S06 — De l'organe au tubule séminifère (3D)

| الحقل | القيمة |
|---|---|
| النوع | 3d |
| المحرك | blender |
| الفصل | Le testicule : de l'organe au tubule |
| لغة الدرس | fr |
| المدة | 36.0 ث (1080 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |
| اللوحة | 04 — عناصر التصميم: flowArrow · isometricCutaway (géologie) · microscope · dnaHelix (génétique) |

## الوصف البصري
Scène 3D fond navy uni : testicule en volume, gangue de scrotum translucide. La caméra avance, le scrotum se dissout, la capsule blanche (albuginée) s'ouvre en deux ; des cloisons blanches découpent le volume en lobules. Zoom dans un lobule : les tubules séminifères s'enroulent en pelotes orange et crème. Le tissu interstitiel reste navy clair avec des capillaires fins. Plan de sortie étiqueté : les pelotes convergent vers de courts tubes droits, qui se rejoignent dans un réseau central, le rete testis. Éclairage neutre, aucun halo, aucun flou lumineux. Aucun chiffre de longueur de tubules à l'écran.

## التصميم (design v2 — اللوحة 04)
> عناصر: flowArrow · isometricCutaway (géologie) · microscope · dnaHelix (génétique)

Le mécanisme se déroule en 3-5 étapes reliées par flèches courbes tracées à la voix ; chaque étape = un nœud Orange 100 numéroté ; la coupe isométrique ou la loupe révèle l'échelle du phénomène. Coupes toutes les 3-5 s, zoom ≤ 110 %. Le plan 3D (si présent) vit ici — un seul Blender max.

## ملاحظات الحركة
plan 1 (0–9 s) approche du testicule ; plan 2 (9–18 s) ouverture de l'albuginée et cloisons ; plan 3 (18–27 s) zoom lobule et déroulement des pelotes ; plan 4 (27–34,5 s) interstitium et capillaires. ease-out-expo à chaque plan, coupes franches entre plans, rotation de caméra ≤ 15°.

## النص على الشاشة
> De l'organe au tubule : albuginée, lobules, tubules séminifères

المصطلحات الفرنسية: Albuginée, Lobule testiculaire, Tubule séminifère, Tissu interstitiel

## التعليق الصوتي
> Entrons dans un testicule. Autour de lui, la peau du scrotum. Puis une capsule blanche et résistante : l'albuginée. Elle envoie vers l'intérieur des cloisons qui découpent l'organe en lobules. Chaque testicule en compte deux à trois cents, soit environ deux cent cinquante. Dans chaque lobule s'enroulent les tubules séminifères. Ce sont des mètres de tube pelotonné dans un petit volume. Un testicule adulte mesure quinze à vingt-cinq millilitres. C'est dans ces tubules que naissent les spermatozoïdes. Entre eux reste un tissu interstitiel, mince et vascularisé.

## العناصر
- مكوّنات: LowerThird
- أيقونات: —

## قائمة التحقق قبل status=final
- [x] نُفذ الوصف البصري كاملاً
- [x] المدة مطابقة ±0.5 ث
- [x] النص LTR ومحاذاته يسارية/وسطية (لا نص داخل 3D — التسميات طبقة Remotion)
- [x] تباين ≥ 4.5:1
- [x] المعاينة تعمل (previewCommand) — لقطات draft للخطط الأربع + preview.mp4
