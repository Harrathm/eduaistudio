---
description: مراجعة علمية وبصرية شاملة لكل ما أُنتج — بوابة الجودة قبل التصدير
agent: scientific-reviewer
subtask: true
---

# مهمة: مراجعة نهائية

الدرس المستهدف: `$ARGUMENTS`
(فارغ = أحدث مجلد درس في `output/`)

اتبع ملف دورك في `.opencode/agent/scientific-reviewer.md` حرفياً:
- افحص lesson.json + storyboard.json + voiceover.md + كل مجلدات scenes/.
- شغّل `python scripts/validate.py output/<slug>/storyboard.json` أولاً.
- الناتج: `output/<slug>/review-report.md` وفق `templates/review-checklist.md`
  بقرار صريح: «مقبول» أو «يحتاج تعديلات».
- ركز على الآليات العلمية (Manim/Blender) والمصطلحات الفرنسية حرفياً.
