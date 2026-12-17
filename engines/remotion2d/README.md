# Unit 2 — محرك الموشن ثنائي الأبعاد (Remotion)

مكتبة عناصر EDUAI Motion Studio: **19 مكوّناً** موثّقاً وقابلاً لإعادة الاستخدام،
بهوية القناة البصرية (بنفسجي EDUAI + Cairo/Tajawal + RTL)، تُبنى بها كل مشاهد
الواجهات والمخططات والرسوم البيانية.

> الفهرس الرسمي: `src/library/library.json` — القاعدة: **أعد الاستخدام قبل الإنشاء**.

---

## البدء السريع

```powershell
cd engines/remotion2d
npm install          # مرة واحدة
npm run verify       # بوابة الجودة: 8 قواعد + typecheck — يجب أن تمر بصفر أخطاء
npm run dev          # افتح Remotion Studio واختر EduaiDemo أو EduaiStories
```

## الأوامر

| الأمر | دوره |
|---|---|
| `npm run verify` | بوابة الجودة كاملة: فحوص `scripts/eduai-verify.mjs` الثمانية + `tsc --noEmit` |
| `npm run lint` | الفحوص الثمانية فقط (بلا typecheck) |
| `npm run dev` | Remotion Studio للمعاينة التفاعلية (يزامن الأصول تلقائياً) |
| `npm run render:demo` | تصدير المشهد التجريبي `EduaiDemo` إلى `out/eduai-demo.mp4` |
| `npm run render:stories` | تصدير معرض المكوّنات `EduaiStories` (كل مكوّن بمعزل) |
| `npm run still:demo` | إطار واحد JPG — اختبار دخان سريع للسلسلة كاملة |
| `npm run docs` | توليد الفهرس الآلي في `docs/COMPONENTS.md` من library.json |
| `npm run assets:sync` | مزامنة أصول الجذر (أيقونات/شعارات/خطوط/خلفيات) إلى `public/` |

## المشهدان الجاهزان

| المعرّف | الدور |
|---|---|
| `EduaiDemo` | درس مصغّر (20 ث) يركّب المكوّنات في سياق: الوظيفة التناسلية عند الرجل |
| `EduaiStories` | معرض المكوّنات: كل مكوّن في قطاع مستقل ببطاقة تعريف — **افتحه قبل تصميم أي مشهد جديد** لترى كل مكوّن حياً ببيانات نموذجية |

## بوابة الجودة — القواعد الثماني (`scripts/eduai-verify.mjs`)

| القاعدة | ما تفرضه |
|---|---|
| R1 مسارات الضبط | استيرادات `theme.ts` و`tsconfig.json` تصل فعلاً لملفات موجودة (اختبار انحدار عطل v2.8) |
| R2 الألوان | لا ألوان hex خام؛ ولا `rgba()` يطابق لون علامة/حالة/نطاق — استعمل `alpha()` من الثيم |
| R3 التوثيق | كل مكوّن له TSDoc واسم PascalCase |
| R4 تكافؤ الفهرس | `library.json` يطابق `src/components/` في الاتجاهين |
| R5 حد الكلمات | لا نص يتجاوز 12 كلمة (`quality.maxWordsPerTextElement`) |
| R6 سجل المشاهد | استيرادات السجل موجودة، معرفات فريدة، مدد موجبة |
| R7 عقد الضبط | ملفات `config/*.json` تحمل كل المفاتيح الملزمة |
| R8 الخطوط والأيقونات | ملفات الخطوط موجودة، وكل اسم أيقونة له svg في `assets/icons/` |

## الأداء عند التصدير

- **التوازي**: نصف الأنوية تلقائياً (بحد أقصى 8). للتجاوز:
  ```powershell
  $env:EDUAI_CONCURRENCY = "12"; npm run render:demo
  ```
- **الخطوط محلية** (`src/fonts.ts`): Cairo وTajawal يُحمّلان من `assets/fonts/`
  عبر `staticFile` — لا اتصال بالإنترنت عند التصدير، ونتيجة حتمية قابلة للتكرار.
  إن فشل التحميل لا يتوقف الفيديو: يُسجل تحذير ويكمل بخط النظام.
- **جودة الإطارات الوسيطة**: JPEG بجودة 90 (الافتراضي 80 يحزّز تدرجات البنفسجي).
- `KineticText` (v3.8): التسطير المسطّح هو الافتراضي — بلا هالة نصية ولا spring لكل كلمة×إطار (أداء أفضل ومظهر تحريري).

## إضافة مكوّن جديد — قواعد المساهمة

1. ملف واحد `src/components/<Name>.tsx` بـ props موثقة TSDoc بالعربية.
2. لا ألوان خام: `domainColor`/`stateColor`/`COLORS`/`alpha()` فقط، والمدد من `DUR`/`STAGGER`/`SPRING`.
3. أضفه إلى `src/library/library.json` (الفئة المناسبة) — وإلا ستفشل قاعدة R4.
4. أضف قطاعاً له في `src/compositions/EduaiStories.tsx` لمعاينته دائماً.
5. `npm run verify` ثم `npm run docs` — كلاهما يجب أن يمر.

## ملاحظات تشغيلية

- `public/` يُبنى آلياً من أصل الجذر — **لا تعدّله يدوياً**.
- الألوان والمدد والخطوط مصدرها `config/eduai.theme.json` و`config/video.properties.json`
  عبر `src/theme.ts` — تعديل الهوية يحدث من هناك فقط.
- عطل تاريخي مُصلح (v2.9): المسار `../../config/` في `theme.ts` كان يشير إلى
  `engines/config/` غير الموجود فيمنع الترجمة كلها؛ الصحيح `../../../config/`
  وقاعدة R1 تمنع عودته.
