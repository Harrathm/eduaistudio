# قوالب مشاهد Manim — دليل الاستعمال

## التشغيل

من داخل مجلد المشهد (`output/<slug>/scenes/Sxx-*/`):

```bash
# معاينة سريعة (480p15)
manim -ql manim_scene.py <SceneClass>

# تصدير نهائي (1080p60 → الناتج داخل media/)
manim -qh --format=mp4 manim_scene.py <SceneClass> --media_dir ../../render/manim_media
# ثم انقل الناتج إلى: render/scenes/Sxx.mp4
```

`manim_scene.py` يبدأ دائماً بـ:

```python
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "engines" / "manim"))
from eduai_style import EduaiScene, THEME, FONT_HEADING, FONT_BODY
```

(هكذا يصل المشهد إلى النمط الموحد مهما كان عمق مجلده.)

## القوالب الأربعة

| القالب | يستعمل لـ | الكلاس الجاهز |
|---|---|---|
| `title_scene.py` | عناوين الدروس وفواصل الفصول المكتوبة | `TitleSceneTemplate` |
| `process_scene.py` | الآليات المتسلسلة (تكوّن النطائف، مراحل انقسام) | `ProcessSceneTemplate` |
| `diagram_scene.py` | المحاور الهرمونية والرجع السلبي | `HormonalAxisTemplate` |
| `formula_scene.py` | المعادلات والرموز الرياضية/الصبغية | `FormulaSceneTemplate` |

## قواعد إلزامية

1. الوراثة من `EduaiScene` — وإلا فشل فحص validate.py (تحذير نمط).
2. الألوان من `THEME` فقط. الخطوط: `FONT_HEADING` / `FONT_BODY`.
3. التسلسل الزمني RTL: أول عنصر يميناً (`rtl_row`).
4. المصطلح الفرنسي تحت العربي (`term_label`): «خلايا لايديغ / Cellules de Leydig».
5. الأرقام لاتينية: 2n، n، 35 °C — عبر `Text` لا `MathTex` إلا للمعادلات الفعلية.

## ملاحظات

- `formula_scene.py` يحتاج LaTeX مثبتاً (MiKTeX على ويندوز / TeX Live على لينكس).
  بقية القوالب لا تحتاجه.
- النص العربي يتطلب خطي Cairo وTajawal على النظام — إن ظهرت مربعات راجع
  `assets/fonts/README.md`.
- لا تعدل `eduai_style.py` إلا لإضافة أداة عامة، ووثقها في تعليق.
