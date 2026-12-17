---
description: تصدير المشاهد ودمجها ومزج الصوت — الحصول على الفيديو النهائي
agent: render-engineer
subtask: true
---

# مهمة: تصدير ودمج

الوسائط: `$ARGUMENTS`
(قد تكون: اسم درس، أو `--only S06` لإعادة مشهد واحد ثم الدمج)

اتبع ملف دورك في `.opencode/agent/render-engineer.md` حرفياً:
- أوامر التصدير من `scene.json` لكل مشهد ومن `config/video.properties.json → engines`.
- رتب المشاهد إلى `render/scenes/` ثم ادمج ثم امزج `voiceover.wav` إن وُجد.
- الناتج النهائي: `output/<slug>/render/<slug>_1080p.mp4`.
- تحقق بـ ffprobe من المدة والدقة، وأبلغ بجدول المشاهد وأي فشل حرفياً.
