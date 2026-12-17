# Pipeline 06 — المراجعة والتصدير (Review & Render Engine)

## المرحلة أ: المراجعة (المسؤول: scientific-reviewer)

### التسلسل

1. شغّل أولاً:
   ```bash
   python scripts/validate.py output/<slug>/storyboard.json
   ```
2. افحص وفق قائمة `templates/review-checklist.md` كاملة (الدقة العلمية 70% من
   الجهد، خصوصاً مشاهد Manim وBlender).
3. احسب الجودة بواسطة `python scripts/quality_score.py output/<slug>` — 부분
   определisé par code + الجزء النوعي من المراجع.
4. اكتب `output/<slug>/quality_assurance_report.json` بقرار صريح (تم رفض / مشروط / مقبول).

### قرار «يحتاج تعديلات»

يعيد المدير توزيع الإصلاحات على الوكلاء المختصين مشهداً مشهداً، ثم `/review` مجدداً.
لا يفتح مسار التصدير قبل «مقبول».

### portes de qualité avant exécution vidéo (v3.9, C5)

Avant toute génération vidéo (étape 13), les conditions suivantes doivent être réunies :

- `validate.py output/<slug>/storyboard.json` au vert (pas d'échec).
- `quality_assurance_report.json` produit avec un statut autre que `rejected`.
- Si `veto.applied: true` → arrêt immédiat, pas de génération vidéo.
- Toutes les corrections de haute gravité (`severity: high`) doivent avoir `reReviewRequired: true` et avoir été re-reviewées.

## المرحلة ب: التصدير (المسؤول: render-engineer)

### 1) تصدير المشاهد

لكل مشهد، نفّذ `renderCommand` من `scene.json` → `render/scenes/Sxx.mp4`:

| المحرك | المصدر | ملاحظة |
|---|---|---|
| remotion | أمر npx remotion render | تأكد من assets:sync قبلها |
| manim | manim -qh --format=mp4 | انقل الناتج إلى scenes/Sxx.mp4 |
| blender | blender --background --python | طويل — أعلم المستخدم |

### 2) الدمج (v3.6 — CLI حتمي)

```bash
python scripts/concat.py output/<slug>            # scenes.txt + merged.mp4 + فحص المدة
# خيارات: --list (القائمة فقط) · --force (إعادة الدمج)
```

السكربت يفشل برمز 1 مع قائمة الملفات المفقودة، ويتحقق أن المدة مقابل
`storyboard.totalDuration` ضمن ±2 ث — لا دمج يدوي بـ ffmpeg إلا لحالة استثنائية
يوثّقها render-engineer في تقريره.

### 3) مزج الصوت

إن وُجد `output/<slug>/voiceover.wav`:

```bash
ffmpeg -i merged.mp4 -i ../voiceover.wav \
  -filter_complex "[0:a][1:a]amix=inputs=2:duration=first:weights=1 1[a]" \
  -map 0:v -map "[a]" -c:v copy <slug>_1080p.mp4
```

إن لم يوجد: انسخ merged باسم نهائي وأبلغ المستخدم بمسار التسجيل المتوقع.

### 4) الفحص النهائي

```bash
ffprobe -v error -show_entries format=duration,size -of default=noprint_wrappers=1 <slug>_1080p.mp4
```

- المدة = مجموع storyboard ±2 ث
- الدقة 1920×1080 والكودك h264
- سجّل جدولاً نهائياً: مشهد / حالة / مدة / حجم

## أعطال شائعة

| العرض | الحل |
|---|---|
| فشل مشهد واحد | أكمل البقية ثم أبلغ بالخطأ الحرفي ووكيله المختص |
| انحراف زمني > 2 ث | راجع durationFrames في المشهد المخالف |
| صوت غير متزامن | التسجيل البشري خالف التوقيتات — أعد التسجيل للمشهد المعني فقط |
