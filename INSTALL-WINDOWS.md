# دليل التنصيب الكامل على جهازك (Windows)

> هذا الدليل مكتوب لجهاز ويندوز حقيقي (PowerShell 5.1 أو أحدث)، بناءً على
> بيئة فعالة مجرّبة: Blender 4.5.10 LTS، بايثون 3.x، Node LTS، OpenCode v2.x.
> إن أردت أقصر طريق فاقرأ `QUICKSTART.md` — هذا الدليل يفصّل كل خطوة وسببها.

## المتطلبات ووظيفة كل أداة

| الأداة | الإصدار | إلزامية | لماذا؟ |
|---|---|---|---|
| Node.js | 18+ | نعم | OpenCode ومحرك Remotion ثنائي الأبعاد |
| OpenCode | أحدث (v2.x) | نعم | «الدماغ» — الوكلاء والأوامر الذكية |
| FFmpeg | أي حديث | نعم | خلط الصوت، الإتقان، تصدير المنصات |
| Python | 3.10+ | نعم | سكربتات التحقق والمكتبة والمشاهد والإتقان |
| Blender | 4.2+ (نستعمل 4.5 LTS) | اختياري | المشاهد ثلاثية الأبعاد والأصول التشريحية |
| Manim CE | 0.18+ | اختياري | الرسوم العلمية الدقيقة (يدعم بايثون حتى 3.12) |
| Git | أي | اختياري | حفظ تاريخ تعديلاتك |

## الخطوة 1 — ثبّت الأدوات الناقصة

افتح PowerShell كمسؤول عادي (لا حاجة لدونات). الصق الأوامر التي تنقصك فقط:

```powershell
winget install OpenJS.NodeJS.LTS        # Node.js 18+ LTS
winget install Python.Python.3.12       # بايثون (اخترنا 3.12 لضمان توافق Manim)
winget install Gyan.FFmpeg              # FFmpeg
npm install -g opencode-ai@latest       # OpenCode
# Blender من blender.org/download — أو:
winget install BlenderFoundation.Blender
```

أغلق الطرفية وافتحها من جديد (لتجديد PATH) ثم تحقق:

```powershell
node --version ; python --version ; ffmpeg -version ; opencode --version ; blender --version
```

> **ملاحظة بايثون 3.15**: إن كانت نسختك 3.15 فسكربتات الاستوديو الأساسية
> (validate/library/voice/mastering/social) تعمل عليها بلا مشاكل — لكن
> Manim يدعم حتى 3.12 فقط. الحل إن احتجته لاحقاً: بيئة منفصلة
> `py -3.12 -m venv engines\manim\.venv`.

## الخطوة 2 — فكّك الحزمة وافحص البيئة

```powershell
# افتراض الحزمة في مجلد التنزيلات:
Expand-Archive "$env:USERPROFILE\Downloads\eduai-motion-studio-v2.1.zip" "E:\projects\" -Force
cd "E:\projects\eduai-motion-studio"

powershell -ExecutionPolicy Bypass -File scripts\setup.ps1
```

السكربت يعمل ثلاثة أشياء: يفحص الأدوات ويطبع `[OK] / [WARN] / [MISSING]` لكل
واحدة مع تلميح التثبيت، يثبّت تبعيات Remotion وأدوات بايثون الاختيارية، ثم
يشغّل التحقق الآلي على مكتبة الأصول والدرس المرجعي. كرره حتى تظهر
«البيئة جاهزة بالكامل».

## الخطوة 3 — اربط عقل الاستوديو (المزود)

### المميز — DeepSeek (جودة قصوى، مدفوع):

```powershell
powershell -ExecutionPolicy Bypass -File scripts\switch-provider.ps1 deepseek
setx DEEPSEEK_API_KEY "sk-..."     # مفتاحك من platform.deepseek.com
```

أعد فتح الطرفية. كل الوكلاء الأحد عشر صاروا DeepSeek (chat للتنفيذ،
reasoner للتحليل والمراجعة).

### المجاني — موديلات OpenCode (بلا مفتاح، بلا بطاقة):

```powershell
powershell -ExecutionPolicy Bypass -File scripts\switch-provider.ps1 console
```

ثم شغّل `opencode` واكتب `/connect` واختر OpenCode وسجّل دخولك، واعتمد بـ `/doctor`.

> لمن يتعامل مع Git Bash فقط: `./scripts/switch-provider.sh deepseek` يعمل
> بنفس الطريقة بالضبط.

## الخطوة 4 — (اختياري، لأصحاب RDP/الأجهزة الافتراضية) المعاينات على المعالج

إذا كانت جلسة عملك عن بعد (RDP) أو بلا بطاقة رسومية، معاينة Blender بـ EEVEE
تنهار بانهيار أصلي (`EXCEPTION_ACCESS_VIOLATION / No OpenGL vendor detected`)
— لأن EEVEE يحتاج سياق OpenGL حقيقي. الحل النهائي:

```powershell
setx EDUAI_ENGINE "cycles"
```

فتصبح كل المعاينات Cycles على المعالج (أبطأ لكن تعمل في كل البيئات).
على جهاز بشاشة مباشرة تبقَّ على EEVEE الافتراضي (أسرع بكثير).

## الخطوة 5 — جرّب سلسلة الإنتاج كاملة على الدرس المرجعي

```powershell
Copy-Item -Recurse examples\fonction-reproductrice-homme output\
opencode
```

داخل البرنامج بالترتيب:

```
/build-video      ← يبني مشاهد الدرس بالمحركات الثلاثة (Remotion + Manim + Blender)
/voice            ← تعليق فصيح متزامن (edge-tts مجاني) — استمع واعتمد
/render           ← الدمج النهائي 1080p
/master           ← موسيقى + ترجمة SRT/ASS + نسخ 1080p/720p مطبّعة
/export-social    ← Reels/TikTok/Facebook + مصغرات + بيانات نشر
```

## الخطوة 6 — أول درس من الصفر

```
/new-lesson <عنوان الدرس وصفه للسنة والمادة>
```

اقرأ `output/<الدرس>/storyboard.preview.md` وعدّل ما تشاء، ثم اكتب «موافق»،
وتابع بـ `/voice` ثم `/review` ثم `/render` ثم `/master` ثم `/export-social`.

## الخطوة 7 — (اختياري) وسّع مكتبة الأصول التشريحية

الأصول المبنية مرة واحدة تعاد استخدامها في كل الفيديوهات القادمة:

```powershell
python scripts\library.py list                 # ماذا يوجد في المكتبة؟
python scripts\library.py export svt-humain-testicule --to output\<درسك>\assets
cd library\svt\humain\appareil-reproducteur-masculin\testicule
blender --background --python build.py -- --preview            # مع GPU
blender --background --python build.py -- --preview --engine cycles   # بلا GPU
```

كل أصل جديد يسجَّل في `library/` مع مصادره العلمية (OpenStax) وخريطة
إعادة استخدامه — هذا هو الأصل التنافسي التراكمي للاستوديو.

## استكشاف الأخطاء الشائعة على ويندوز

| المشكلة | الحل |
|---|---|
| `opencode` خطأ «Database is not empty and has no session table» | خليط إصدارات v1/v2 يشارك قاعدة البيانات ذاتها — حدّث الكل: `npm i -g opencode-ai@latest` ثم احذف الطرفيات القديمة، ولا تشغّل v1 وv2 على نفس `~\.local\share\opencode` |
| «running scripts is disabled on this system» | سكربتاتنا تعمل دون تغيير السياسة عبر `powershell -ExecutionPolicy Bypass -File ...` |
| `node` غير معروف بعد التثبيت | أعد فتح الطرفية (PATH يتجدد عند الإغلاق فقط) |
| المعاينة تنهار `EXCEPTION_ACCESS_VIOLATION` + `No OpenGL vendor detected` | ليست مشكلة سكريبت: `--engine cycles` أو `setx EDUAI_ENGINE "cycles"` — الملف .blend يكون محفوظاً أصلاً قبل الانهيار |
| `ValueError: ... should contain 3 items, not 4` عند بناء أصول | أصلح في v2.1 — تأكد أنك مستبدل `engines\blender\library\organs.py` بالنسخة الجديدة |
| `NotADirectoryError` عند `library.py export` | أصلح في v2.1 — تأكد من `scripts\library.py` الجديدة |
| Remotion لا يرى الأيقونات | `npm run assets:sync` داخل `engines\remotion2d` (يجري تلقائياً قبل dev/render) |
| 429 من مزود مجاني | انتظر الغد أو بدّل مؤقتاً: `scripts\switch-provider.ps1 groq` |
| صوت عربي مربعات في Manim | ثبت خطي Cairo وTajawal (دليل `assets\fonts\README.md`) |

## أين تقرأ أكثر؟

- البنية والفلسفة والأوامر: `README.md`
- دليل الوحدات السبع: `docs/UNITS.md`
- دليل كل مرحلة إنتاج (01..09): `pipelines/`
- كتالوج مكوّنات Remotion: `docs/COMPONENTS.md`
- مزودات الموديلات المجانية: `docs/FREE-MODELS.md`
- قواعد الهوية البصرية: `config/brand.md`
