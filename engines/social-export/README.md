# Social Media Export — التصدير الاجتماعي (v2 / Unit 6)

> **الوحدة 6 من الإصدار الثاني**: الفيديو نفسه يخرج بصيغ YouTube وFacebook
> وReels وTikTok مع مصغرات مناسبة — دون إعادة إنتاج أي مشهد.

## الملفات

| الملف | الدور |
|---|---|
| `export.py` | إعادة التأطير 9:16 + المقاطع المختصرة الذكية + تصدير المنصات |
| `thumbnails.py` | مصغرات من قالب SVG بالهوية (SVG دائماً، PNG عند توفر محول) |
| `metadata.json` | قوالب العناوين والأوصاف والوسوم لكل منصة + سياسة النشر |
| `config/social.formats.json` | مواصفات المنصات الأربع (الأبعاد، المدد، المناطق الآمنة) |

## صيغ الإخراج

| المنصة | الأبعاد | المدة | المصدر | ملاحظة |
|---|---|---|---|---|
| YouTube | 1920×1080 | كما هي | master 1080p | المنصة الأم |
| Facebook | 1280×720 | كما هي | يوصى burned-ar | ترجمة محروقة (مشاهدة صامتة) |
| Reels | 1080×1920 | 15–90 ث | highlight | blur-pad + مناطق آمنة |
| TikTok | 1080×1920 | 21–180 ث | highlight ~75 ث | blur-pad + وسوم مزدوجة |

## إعادة التأطير (reframe)

- **blur-pad** (الافتراضي): الفيديو كاملاً في المنتصف وخلفية مشوشة منه —
  لا يضيع أي محتوى تعليمي. الفلتر في `social.formats.json → reframeModes`.
- **center-crop**: للتركيز على عضو مركزي — يفقد الأطراف، قرار واعٍ فقط.

## المقطع المختصر الذكي (highlight)

لا يدخل درس 6-8 دقائق في Reels. الأداة تختار:

1. **دائماً**: intro (Hook) + outro (CTA)
2. **بالأولوية**: حسب `sceneTypesPriority` لكل منصة (reels: concept/process/3d،
   tiktok: quiz أولاً — التفاعل)
3. **حتى بلوغ** المدة الهدف دون تجاوز سقف المنصة
4. التجميع بـ ffmpeg concat من `render/scenes/Sxx.mp4` — لذا يتطلب تصدير
   المشاهد منفصلة (وهي الطريقة القياسية في v1 أصلاً).

## التشغيل

```bash
# كل المنصات
python engines/social-export/export.py output/<slug> --platform all

# منصتان فقط
python engines/social-export/export.py output/<slug> --platform reels,tiktok

# المصغرات (بعد التصدير أو مستقلة)
python engines/social-export/thumbnails.py output/<slug>
python engines/social-export/thumbnails.py output/<slug> --platform youtube --hook "سطر جذب مخصص"
```

## النواتج

```
output/<slug>/social/
├── <slug>_youtube.mp4
├── <slug>_facebook.mp4
├── <slug>_reels.mp4            (+ <slug>_reels_highlight.mp4 وسيط)
├── <slug>_tiktok.mp4
├── thumbnails/<slug>_youtube.png|svg  …
└── social-export.json          (بيان وفق schemas/social-export.schema.json)
```

## سياسة النشر (ملزمة)

1. **لا رفع آلي لأي منصة** — الأدوات تولد الملفات وبيانات النشر فقط.
2. بيانات النشر (عنوان/وصف/وسوم) يعرضها الوكيل من `metadata.json` على
   المستخدم للمراجعة — ثم يرفع المستخدم بنفسه.
3. أوقات النشر المثلى لتونس مذكورة في `metadata.json → publishingPolicy`.
