# S11 — المركب الرئيسي CMH والطعم

| الحقل | القيمة |
|---|---|
| المحرك / النوع | remotion / diagram (C04) |
| المدة | 45.0 ث (1350 إطاراً) |
| compositionId | `immunite-S11-diagram` |
| المعاينة | `scenes/S11-diagram3/preview.mp4` (0–45 إطاراً، scale 0.5) |

## ما يعرضه المشهد
1. AnimatedTitle «CMH: جينات A B C D على الكروموسوم 6» مع أيقونة كروموسوم.
2. تكبير الكروموسوم 6: أربعة مواضع A/B/C/D تظهر تباعاً؛ A/B/C إلى HLA classe I وD إلى classe II؛ شارة «كل جزيء HLA يتكون من سلسلتين» (F09).
3. ComparisonSplit RTL: تطابق العلامات إلى قبول الطعم / عدم التطابق إلى رفض الطعم.
4. أنواع الطعم الخمسة: autogreffe · homogreffe · isogreffe · allogreffe · xénogreffe.
5. تصحيح تصور خاطئ: warning «القبول لا يعتمد على المجموعة الدموية وحدها» ثم success «التوافق النسيجي HLA وCMH هو الأساس».

## ما يراجعه scientific-reviewer
- الجينات الأربعة والكروموسوم 6 (F07/F08) وسلسلتا HLA (F09) مطابقة لـ lesson.json.
- علاقة قبول/رفض الطعم مرتبط بتطابق HLA لا بالمجموعة الدموية وحدها.
- أسماء أنواع الطعم مكتوبة كما في المصدر الفرنسي (لا ترجمة مختلقة).

## ملاحظة تقنية
- استُعمل shim محلي لـ `COLORS.shadow` داخل ملف المشهد فقط (خلل قديم في ComparisonSplit المشترك لم يُعدَّل).
- الانتقالات fade/fade عبر TransitionStack؛ شريط الفصل C04 من SceneShell.
