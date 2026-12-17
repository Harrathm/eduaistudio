---
description: تحليل درس علمياً فقط — استخراج الأهداف والمصطلحات والحقائق إلى lesson.json
agent: svt-editor
subtask: true
---

# مهمة: تحليل درس

المصدر أو الموضوع: `$ARGUMENTS`

اتبع ملف دورك في `.opencode/agent/svt-editor.md` حرفياً:
- اقرأ `schemas/lesson.schema.json` قبل البناء.
- لغة الدرس (v2.3): العربية افتراضياً؛ إن طلب المستخدم فرنسية/إنجليزية فاكتب
  `"language": "fr"` أو `"en"` في lesson.json واتبع قواعد لغتها في ملف دورك.
- الناتج: `output/<slug>/lesson.json` (أنت من يحدد slug).
- التحقق إجباري: `python scripts/validate.py output/<slug>/lesson.json`.
- أعد تقريراً موجزاً بالنهاية: الأهداف، اللغة المعتمدة، عدد المصطلحات والمفاهيم، وأي معلومة
  ذات ثقة منخفضة تحتاج رأي المستخدم.
