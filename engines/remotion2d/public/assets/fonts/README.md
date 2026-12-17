# الخطوط المحلية (v3.0 — Charte graphique 2026)

## الاستراتيجية المعتمدة

الوضع الافتراضي (v3.0): مشروع Remotion يحمّل الخطوط محلياً من هذا المجلد
عبر `src/fonts.ts` (بلا إنترنت ولا `@remotion/google-fonts`) — وهي:

- **Playfair Display** — عناوين الدروس اللاتينية (charte 2026)
- **Inter** — المتون والواجهات اللاتينية (charte 2026)
- **Cairo** + **Tajawal** — تغطية الدروس العربية (تُسقط عليها سلاسل
  `theme.ts` المحرفَ العربي تلقائياً)

## البنية

```
assets/fonts/
├── PlayfairDisplay/            ← عناوين charte 2026 (OFL)
│   ├── PlayfairDisplay-400i.ttf   (Italic — توقيع «AI» في الشعار)
│   ├── PlayfairDisplay-700.ttf    (Bold)
│   ├── PlayfairDisplay-800.ttf    (ExtraBold — عناوين المصغرات)
│   └── OFL.txt
├── Inter/                      ← متون charte 2026 (OFL)
│   ├── Inter-400.ttf              (Regular)
│   ├── Inter-500.ttf              (Medium — surtitres/chapeaux)
│   ├── Inter-600.ttf              (SemiBold)
│   ├── Inter-800.ttf              (ExtraBold — badges/chips)
│   └── OFL.txt
├── Cairo/                      ← عناوين عربية (متغير 200-1000)
│   ├── Cairo-VariableFont_wght.ttf
│   └── OFL.txt
└── Tajawal/                    ← متون عربية
    ├── Tajawal-Regular.ttf / -Medium.ttf / -Bold.ttf
    └── OFL.txt
```

## التثبيت على النظام (لازم لـ Manim وrsvg-convert)

- **Windows**: حدد ملفات ttf ثم زر يمين ثم «تثبيت للمستخدم».
- **Linux**: انسخها إلى `~/.local/share/fonts` ثم نفّذ `fc-cache -f`.
- **macOS**: افتحها بـ Font Book واضغط Install.

تحقق من نجاح التثبيت: `fc-list | grep -i playfair` و `fc-list | grep -i inter`
(على Linux/macOS)، أو من داخل Manim بتجربة مشهد نصي لاتيني.

## ملاحظات

- كل الخطوط ترخيص OFL — إعادة التوزيع مسموحة داخل الحزمة.
- المصدر: Google Fonts (نفس الملفات المستعملة في EDUAI_Charte_Graphique).
- `sync-assets.js` يزامن هذا المجلد كاملاً إلى `engines/remotion2d/public/assets/`
  تلقائياً قبل dev/render — لا خطوة إضافية مطلوبة.
