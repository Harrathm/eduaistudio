---
description: فحص البيئة الكامل — المزود النشط والمحركات والخطوط والأدوات المساعدة
agent: director
subtask: true
---

# مهمة: فحص بيئة الاستوديو

نفّذ الفحوص التالية واحداً واحداً وسجل النتيجة أمام كل بند، ثم أعط حكماً نهائياً
عن الجاهزية وما يمكن إنتاجه وما يتعذر قبل التثبيت.

## الفحوص

1. **المزود النشط**: اقرأ قيمة `"model"` من `opencode.json`:
   `python3 -c "import json; print(json.load(open('opencode.json'))['model'])"`
   ثم حدد المزود من بادئة المعرّف (قبل أول `/`) وتحقق من جاهزيته:
   - `opencode/` → موديلات OpenCode المجانية: يكفي ربط الحساب مرة واحدة عبر
     `/connect` داخل opencode واختيار المزود «OpenCode».
   - `deepseek/` → `DEEPSEEK_API_KEY` موجود في البيئة؟
   - `openrouter/` → `OPENROUTER_API_KEY` موجود، أو ربط عبر `opencode auth login`.
   - `google/` → ربط عبر `opencode auth login` (اختر Google).
   - `groq/` → ربط عبر `opencode auth login` (اختر Groq).
   - `ollama/` → `curl -s http://localhost:11434/api/tags` يستجيب؟

   في كل الحالات: لا تطبع قيمة أي مفتاح أبداً — فقط «موجود/غائب».
   إن كان المزود متعطلاً (رصيد/مفتاح/حد) وجّه المستخدم فوراً إلى أمر
   `/fallback` — أو من طرفية: `python scripts\provider-fallback.py check`
   ثم `python scripts\provider-fallback.py` لقائمة الخيارات العاملة.
   إن رغب المستخدم في تغيير المزود يدوياً وجّهه إلى:
   `./scripts/switch-provider.sh <console|openrouter|gemini|groq|ollama|deepseek>`
   (الدليل الكامل: `docs/FREE-MODELS.md`).
2. **Node.js**: `node --version` (المطلوب 18+).
3. **حزمة Remotion**: وجود `engines/remotion2d/node_modules` — إن غاب فالأمر
   `cd engines/remotion2d && npm install` لم ينفذ بعد.
4. **Python**: `python3 --version` (المطلوب 3.10+).
5. **Manim**: `manim --version` (اختياري — يوقف محرك الرسوم العلمية فقط).
6. **Blender**: `blender --version` (اختياري — يوقف المحرك ثلاثي الأبعاد فقط).
7. **FFmpeg**: `ffmpeg -version` (إلزامي للدمج).
8. **الخطوط العربية على النظام**: `fc-list | grep -iE "cairo|tajawal"` على
   Linux/macOS — على Windows اكتب «تحقق يدوياً من تثبيت Playfair Display وInter وCairo وTajawal».
9. **سلامة ملفات الإعداد**: `python scripts/validate.py --all`.
10. **الأصول**: عدد ملفات SVG في `assets/icons` و`assets/backgrounds`.

## ناتج التقرير

جدول: | البند | الحالة | الأثر إن غاب | أمر التثبيت المقترح |
ثم خلاصة من ثلاثة أسطر: ما يعمل الآن، ما ناقص، والخطوة المقترحة الأولى.

لا تثبت أي شيء من تلقاء نفسك — اعرض الأوامر ودع المستخدم يقرر.
