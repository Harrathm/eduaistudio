# Pipeline 03 — بناء المشاهد ثنائية الأبعاد (2D Motion Engine — Remotion)

## الهدف

تنفيذ كل مشاهد Remotion (عناوين، مخططات تشريحية، مقارنات، عدّادات، Quiz، ملخص،
خاتمة) من مكتبة `engines/remotion2d` القابلة لإعادة الاستخدام.

## تجهيز أول مرة

```bash
cd engines/remotion2d
npm install          # مرة واحدة
npm run assets:sync  # مزامنة الأيقونات/الخلفيات من assets/ إلى public/
```

ملاحظة: `assets:sync` تجري تلقائياً قبل `dev` و`render` (سكريبتات pre-hooks).

## الخطوات لكل مشهد (المسؤول: motion-designer)

1. **اقرأ**: بيانات المشهد من storyboard.json + `docs/COMPONENTS.md` + `src/theme.ts`.
2. **أنشئ كود المشهد** في `engines/remotion2d/src/scenes/<slug>/Sxx-<kebab>.tsx`:
   - يصدّر المكوّن + `Sxx_META` ({id, durationInFrames, component})
   - يستعمل مكوّنات المكتبة حصراً
   - يسجّل نفسه بسطر في `src/scenes/index.ts` (السجل المركزي)
3. **أنشئ مجلد البيانات** `output/<slug>/scenes/Sxx-<kebab>/`:
   - `scene.json` (وفق schemas/scene.schema.json — engine: remotion + compositionId)
   - `preview.md`
4. **قيود الكود**:
   - الألوان والمدد والخطوط من `theme.ts` فقط — لا قيم صلبة
   - اتجاه النص يتبع لغة الدرس (RTL للعربية، LTR للفرنسية/الإنجليزية — v2.4)
   - `durationInFrames = round(durationSeconds × 30)`
   - الأيقونات عبر `Icon` بـ `staticFile('assets/icons/<name>.svg')`
5. **عاين**:
   ```bash
   cd engines/remotion2d
   npx remotion render src/index.tsx S03_anatomie \
     ../../output/<slug>/scenes/S03-*/preview.mp4 --frames=0-45 --scale=0.5
   ```
   فشل الترجمة = إصلاح فوري قبل التسليم. صورة واحدة تكفي كحد أدنى:
   `--frames=0-1 --image-format=jpeg`.
6. **وثّق** في preview.md: ما يعرضه المشهد وما يراجعه المراجع.

## أمر التصدير النهائي (يكتبه في scene.json)

```bash
npx remotion render src/index.tsx S03_anatomie \
  <output>/render/scenes/S03.mp4 --codec=h264 --crf=18
```

## بوابة الخروج لكل مشهد

- [ ] الترجمة والمعاينة نجحتا
- [ ] `python scripts/validate.py scenes/Sxx-*/scene.json` ناجح
- [ ] لا قيم ألوان صلبة في الكود (مراجعة بصرية سريعة بـ grep على `#`)

## أعطال شائعة

| العرض | الحل |
|---|---|
| أيقونات لا تظهر | `npm run assets:sync` ثم أعد المعاينة |
| خط عربي مكسور | تحقق من تحميل الخطوط في src/fonts.ts |
| مشهد طويل جداً في المعاينة | durationInFrames لا يطابق scene.json |
