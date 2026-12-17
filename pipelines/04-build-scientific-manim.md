# Pipeline 04 — الرسوم العلمية الدقيقة (Scientific Animation Engine — Manim)

## الهدف

تنفيذ الآليات العلمية التي تفرضها دقة الحركة: تسلسلات خلوية (تكوّن النطائف)،
محاور هرمونية برجع سلبي، رموز صبغية ومعادلات.

## تجهيز أول مرة

```bash
pip install manim          # + متطلبات النظام في وثائق Manim الرسمية
fc-list | grep -iE "cairo|tajawal"   # الخطوط العربية مثبتة؟ (ضروري)
```

على Windows: ثبّت Cairo وTajawal من مجلد `assets/fonts/` (زر يمين ← تثبيت).

## الخطوات لكل مشهد (المسؤول: manim-animator)

1. **اقرأ**: بيانات المشهد + `engines/manim/eduai_style.py` + القالب الأنسب من
   `engines/manim/templates/` (process / diagram / formula).
2. **أنشئ** في `output/<slug>/scenes/Sxx-<kebab>/`:
   - `scene.json` (engine: manim + sceneClass)
   - `manim_scene.py`: `class SxxXxx(EduaiScene)` — الوراثة من EduaiScene إلزامية
   - `preview.md`
3. **قيود الكود**:
   - الألوان من `eduai_style.py` (THEME) فقط — لا `#hex` صلبة
   - العربية: `Text(..., font="Tajawal")`، العناوين `font="Cairo"`
   - التسلسل الزمني من اليمين لليسار: `.arrange(RIGHT, direction=...)` مقلوبة
     أي رتب العناصر يدوياً بحيث الأول يميناً
   - `LaggedStart` للمتتابعات، `run_time` محسوبة ليطابق زمن المشهد ±1 ث
4. **عاين**:
   ```bash
   cd output/<slug>/scenes/Sxx-*/
   manim -ql manim_scene.py SxxXxx
   # الناتج: media/videos/manim_scene/480p15/SxxXxx.mp4
   ```
5. **أمر التصدير النهائي** (يسجله في scene.json):
   ```bash
   manim -qh --format=mp4 manim_scene.py SxxXxx \
     --media_dir ../../render/manim_media
   # ثم ينقل الناتج إلى render/scenes/Sxx.mp4 (يعرفه render-engineer)
   ```

## بوابة الخروج لكل مشهد

- [ ] المعاينة تعمل بلا استثناءات ولا نص مكسور (مربعات)
- [ ] التسلسل العلمي مطابق حرفياً لما في storyboard.json وlesson.json
- [ ] `python scripts/validate.py scenes/Sxx-*/scene.json` ناجح
- [ ] الزمن الفعلي ±1 ث من المقرر

## أعطال شائعة

| العرض | الحل |
|---|---|
| مربعات مكان العربية | الخط غير مثبت على النظام — راجع assets/fonts/README.md |
| خطأ Pango/Cairo | متطلبات Manim النظامية ناقصة — اتبع وثيقة التثبيت الرسمية |
| حركة أسرع من التعليق | خفّض run_time وأضف self.wait |
