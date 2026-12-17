---
description: توليد التعليق الصوتي للدرس (فصحى/دارجة/فرنسية/إنجليزية) ومزامنته كلمة-بكلمة
agent: voice-engineer
subtask: true
---

# مهمة: التعليق الصوتي

الوسائط: `$ARGUMENTS`
(قد تكون: اسم درس، أو `--only S06` لمشهد واحد، أو `--lang fr-FR`، أو `--provider human`)

اتبع ملف دورك في `.opencode/agent/voice-engineer.md` حرفياً:
- تحقق أولاً من اعتماد الستوري بورد (بوابة بشرية سابقة).
- لغة الدرس تُقرأ تلقائياً من `storyboard.voiceoverLanguage` (v2.3) — بلا --lang.
- الأصوات والسياسات من `engines/voice/voices.json` — عربي افتراضياً، وfr/en عند طلب الدرس بها.
- التوليد ثم `sync.py` ثم `validate.py` على voice.json.
- اعرض على المستخدم عينة صوتية قبل اعتماد الدفعة، وأبلغ بجدول المشاهد.
