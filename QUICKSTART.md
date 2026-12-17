# البدء السريع — من صفر إلى أول فيديو في عشر دقائق

> هذا أقصر طريق ممكن. التفصيل الكامل على جهاز ويندوز: `INSTALL-WINDOWS.md`.

## 0) افتح PowerShell داخل مجلد المشروع

```powershell
cd "E:\projects\EDUAI_STUDIO_motionV2.0"   # أو المجلد الذي فككت فيه الحزمة
```

## 1) فحص وتجهيز البيئة بأمر واحد

```powershell
powershell -ExecutionPolicy Bypass -File scripts\setup.ps1
```

السكربت يفحص Node.js وPython وFFmpeg وOpenCode وBlender، يثبّت تبعيات Remotion
وأدوات بايثون الاختيارية، ويتحقق من سلامة ملفات الاستوديو.
عالج أي سطر `[MISSING]` وفق التلميح المكتوب أمامه ثم أعد السكربت حتى تصبح
النتيجة «البيئة جاهزة بالكامل».

## 2) شغّل الاستوديو واربط حسابك المجاني

```powershell
opencode
```

داخل البرنامج:

```
/connect   ← اختر المزود OpenCode وسجّل دخولك (مجاني، بلا بطاقة بنكية)
/doctor    ← تأكد أن كل شيء أخضر
```

الافتراضي مضبوط على الموديلات المجانية. للتبديل إلى DeepSeek المدفوع لاحقاً:

```powershell
powershell -ExecutionPolicy Bypass -File scripts\switch-provider.ps1 deepseek
setx DEEPSEEK_API_KEY "sk-..."    # مفتاحك من platform.deepseek.com ثم أعد فتح الطرفية
```

## 3) أول درس (جلسة نموذجية)

```
you: /new-lesson الوظيفة التناسلية عند الرجل — الرابعة علوم تجريبية، 7 دقائق

  ← يُنتج lesson.json + storyboard.json + voiceover.md ثم يتوقف

you: اقرأ output/<الدرس>/storyboard.preview.md  ثم اكتب: موافق

  ← يولّد هيكل المشاهد الآلي (Unit 4) ويبني كل مشهد بمحركه

you: /voice      ← تعليق صوتي فصيح متزامن كلمة-بكلمة (مجاني عبر edge-tts)
you: /review     ← مراجعة علمية — أنت البوابة الأخيرة
you: /render     ← تصدير المشاهد والدمج → الفيديو النهائي 1080p
you: /master     ← موسيقى + مؤثرات + ترجمة + نسخ 1080p/720p مطبّعة
you: /export-social ← Reels وTikTok وفيسبوك + المصغرات + بيانات النشر
```

## 4) درس جاهز للتجربة فوراً (دون بناء من الصفر)

```powershell
Copy-Item -Recurse examples\fonction-reproductrice-homme output\
opencode
# ثم داخل البرنامج:  /build-video   ← يجرب كل الخطوات على الدرس المرجعي
```

## 5) إن كنت على RDP أو جهازاً افتراضياً أو بلا بطاقة رسومية

المعاينات بـ EEVEE ستنهار (`EXCEPTION_ACCESS_VIOLATION`). اجعل المعاينات
تعمل على المعالج مرة واحدة وإلى الأبد:

```powershell
setx EDUAI_ENGINE "cycles"
```

ثم أعد فتح الطرفية. التفصيل: `engines/blender/README.md` قسم الانهيار عند المعاينة.
