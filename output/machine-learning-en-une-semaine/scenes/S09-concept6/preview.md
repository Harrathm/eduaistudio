# S09 — Jour 5 — Détection d'anomalies (LOF)

| الحقل | القيمة |
|---|---|
| النوع | concept |
| المحرك | remotion |
| الفصل | Jour 5 — La détection d'anomalies |
| لغة الدرس | fr |
| المدة | 35.5 ث (1065 إطاراً) |
| الانتقال | fade ← في / fade ← خارج |

## الوصف البصري
Nuage de points serrés avec un seul point isolé loin du groupe, entouré d'un cercle rouge d'alerte et d'un badge « anomalie ».

## ملاحظات الحركة
Points qui se regroupent ; point isolé qui s'écarte ; cercle rouge qui se dessine autour ; badge danger apparaît.

## النص على الشاشة
> Détection d'anomalies (LOF)

المصطلحات الفرنسية: Anomalie

## التعليق الصوتي
> La détection d'anomalies repère les points très différents de la majorité, comme une fraude bancaire ou une bouteille défectueuse sur une chaîne de production. C'est de l'apprentissage non supervisé, car il n'y a pas d'étiquette de vérité terrain. La méthode Local Outlier Factor, ou LOF, mesure l'isolement de chaque point. Un score d'isolement élevé indique qu'un point ne ressemble à aucun voisin proche. Un point isolé loin du nuage de données est signalé comme anomalie, utile pour détecter la fraude ou le défaut de fabrication.

## العناصر
- مكوّنات: CalloutBadge
- أيقونات: alert-triangle

## قائمة التحقق قبل status=final
- [ ] نُفذ الوصف البصري كاملاً
- [ ] المدة مطابقة ±0.5 ث
- [ ] النص LTR ومحاذاته يسارية/وسطية
- [ ] تباين ≥ 4.5:1
- [ ] المعاينة تعمل (previewCommand)
