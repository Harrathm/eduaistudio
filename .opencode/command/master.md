---
description: الإتقان النهائي — صوت + موسيقى + مؤثرات + ترجمة متزامنة + نسخ متعددة
agent: mastering-engineer
subtask: true
---

# مهمة: الإتقان

الوسائط: `$ARGUMENTS`
(قد تكون: اسم درس، أو `--profile clean|burned-ar`، أو `--preview` لمعاينة سريعة)

اتبع ملف دورك في `.opencode/agent/mastering-engineer.md` حرفياً:
- تحقق من merged.mp4 وvoice.json قبل البدء.
- الترجمة أولاً (subtitles.py) ثم الإتقان وفق profiles.json.
- لا نسخة بلا loudnorm -16 LUFS، ولا موسيقى بلا ترخيص موثق.
- تحقق بـ ffprobe من كل ناتج + validate.py على بيان الإتقان.
