---
description: حصاد أصل علمي من درس منجز إلى مكتبة الأصول U7 — بناء + مراجعة علمية + نشر في المخزن
agent: director
subtask: true
---

# مهمة: حفظ أصل في مكتبة U7 (Anatomical Asset Library)

الوسائط: `$ARGUMENTS`
(وصف الأصل المطلوب حفظه: «البربخ من الدرس المرجعي»، أو معرف موجود، أو slug مشهد)

## القاعدة قبل كل شيء
ابحث أولاً: `python scripts/library.py list` — **الأصل الموجود لا يُكرَّر**.
إن وُجد مشابه، اعرضه على المستخدم واسأل: اعتماد الموجود أم إنشاء إصدار جديد
(SemVer ثالث/ثاني/أول حسب طبيعة التعديل).

## خطوات الحصاد (بالترتيب، بلا تخطي)

1. **التأهيل**: يُرشَّح للنشر ما استُخدم فعلاً في درس منجز، أو ما يُتوقع
   إعادة استخدامه في فيديوهين فأكثر، أو ما طلبه المستخدم صراحة.
2. **مجلد الأصل**: أنشئ
   `library/<domain>/<theme>/<system>/<organe>/` وأدخل:
   - `asset.json` وفق `library/schemas/asset.manifest.schema.json` — لا يخرج
     عن المخطط أبداً.
   - أصول Blender: `build.py` يستدعي بنّاءً جاهزاً من `engines/blender/library/`
     (إن غاب البنّاء فتلك مهمة U1 أولاً: أضف البنّاء ثم ابنِ الأصل).
   - أصول Remotion: ملف SVG/TSX مباشر بألوان الهوية.
   - `reuseFor`: أدرج الفيديوهات المتوقعة بأدوارها — هذا حقل الميزة التراكمية.
   - `sources`: مراجع OpenStax/الكتاب المدرسي حصراً — الأصل بلا مصدر لا يتجاوز draft.
3. **البناء والمعاينة** (أصول Blender):
   `blender --background --python build.py -- --preview`
   ثم اعرض `preview.png` على المستخدم. أصل بلا بناء ناجح لا يُنشر.
4. **بوابة بشرية إجبارية (سياسة semi)**: انتظر قرار `scientific-reviewer`
   ثم المستخدم. عند القبول: `status=validated` + `review.status=approved` +
   التاريخ وقائمة checklist. عند الرفض: سجّل الملاحظات في `notes` وأعد من الخطوة 3.
5. **النشر**: `python scripts/library.py validate` ثم
   `python scripts/library.py index` — يجب أن ينجحان معاً.
6. **تحديث العدادات**: `config/studio.properties.json → units.u7_asset_library.assetsCount`
   وجدول أرقام `docs/UNITS.md`.

## الممنوعات
- لا تنشر أصلاً بحالة `review` كأنه `validated` — البوابة البشرية خط أحمر.
- لا تنسخ ملفات `.blend` من مجلد درس داخل المخزن — الأصل يُبنى من `build.py`
  دائماً (قابلية التكرار) والموديل ناتج وليس مصدراً.
- لا تعدل `library/INDEX.json` يدوياً — يُولَّد حصراً بأمر index.
