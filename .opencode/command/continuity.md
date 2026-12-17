---
description: تشغيل EDUAI Continuity Engine للتحقق من الاستمرارية بين المشاهد
agent: director
subtask: true
---

# أمر: محرك الاستمرارية (Continuity Engine)

الدرس المستهدف: `$ARGUMENTS`
(فارغ = أحدث مجلد درس في `output/`)

## تعليمات التنفيذ

1. حدد الدرس وتحقق من وجود `storyboard.json`.
2. شغّل محرك الاستمرارية:
   ```bash
   python scripts/continuity_engine.py output/<slug>/storyboard.json
   ```
3. تحقّق من الناتج:
   - `continuity_graph.json`: الرسم البياني للاعتماديات بين المشاهد (لا يجب أن يحتوي على دوائر).
   - `continuity_report.md`: تقرير الاستمرارية مع الأخطاء والتحذيرات.
4. إذا وجدت أخطاء (cycle، حقيقة غير موثقة، عدم توازن incoming/outgoing context):
   - أبلغ المخرج (director) بالإصلاح المطلوب.
   - لا تُقبِل الستوري بورد قبل تصحيح الأخطاء.
5. إذا كان التقرير نظيفًا (Continuité OK): اعتمد ووجه إلى `/build-video`.

## قواعد

- لا مشهد يُبنى دون أن يمرّ عبر محرك الاستمرارية أولاً.
- 거절 أي مشهد له `prerequisites` ولا يحمل `incoming_context`.
- 거절 أي انتقال `fade/fade` دون تبرير سردي (إلا للمشاهد intro/outro).
- أي حقيقة في `factsUsed` يجب أن توجد في `lesson.json → facts`.
