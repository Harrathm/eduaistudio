---
description: بناء السيناريو والستوري بورد والسكريبت الصوتي من lesson.json مع حقول الاستمرارية
agent: storyboard-architect
subtask: true
---

# مهمة: ستوري بورد

الدرس المستهدف: `$ARGUMENTS`
(فارغ = أحدث مجلد درس في `output/` — اكتشفه بنفسك بترتيب التعديل)

اتبع ملف دورك في `.opencode/agent/storyboard-architect.md` حرفياً:
- اقرأ lesson.json للدرس + `config/video.properties.json` + `schemas/storyboard.schema.json`.
- انقل `lesson.json.language` إلى `voiceoverLanguage` في الستوري بورد (v2.3)،
  واكتب النصوص في `voiceover.<lang>` و`onScreenText.<lang>` بنفس اللغة.
- أضف حقول الاستمرارية لكل مشهد (v3.9 — EDUAI Continuity Engine):
  - `learning_objective`: الهدف التعليمي الدقيق للمشهد.
  - `scientific_concepts`: المفاهيم العلمية المرتبطة بـ lesson.json → concepts/facts.
  - `prerequisites`: معرفات مشاهد Sxx السابقة التي يعتمد عليها هذا المشهد.
  - `incoming_context`: ما يستلمه المشهد من المشهد السابق.
  - `outgoing_context`: ما ينقله المشهد للمشهد التالي.
  - `continuity_constraints`: قائمة القيود (scientific/pedagogical/narrative/visual/temporal).
  - `transitions.in_justification` و `transitions.out_justification`: تبرير سردي لكل انتقال.
- النواتج الثلاثة: `storyboard.json` + `storyboard.preview.md` + `voiceover.md`
  (قالب السكريبت: `templates/voiceover.md`).
- التحقق إجباري: `python scripts/validate.py output/<slug>/storyboard.json`.
- استدعاء محرك الاستمرارية إجباري بعد بناء الستوري بورد:
  `python scripts/continuity_engine.py output/<slug>/storyboard.json`
  (يجب ألا يحتوي الرسم البياني على دوائر، وأن يكون incoming_context متسقاً مع outgoing_context).
- تأكد أن المدة الكلية ضمن 360-480 ثانية ومجموع الكلمات ضمن ميزانية لغة الدرس
  (ar: 780-1000 / fr,en: 900-1150).
