---
description: تصدير الفيديو بصيغ المنصات (YouTube/Facebook/Reels/TikTok) + المصغرات + بيانات النشر
agent: social-exporter
subtask: true
---

# مهمة: التصدير الاجتماعي

الوسائط: `$ARGUMENTS`
(قد تكون: اسم درس، أو `--platform reels,tiktok` لمنصات محددة)

اتبع ملف دورك في `.opencode/agent/social-exporter.md` حرفياً:
- المواصفات من `config/social.formats.json` والمقاطع المختصرة تُعرض على المستخدم.
- export.py ثم thumbnails.py (بموافقة على سطر الجذب).
- بيانات النشر من metadata.json تُعرض نصاً للمراجعة البشرية.
- لا رفع آلي لأي منصة — أبداً.
