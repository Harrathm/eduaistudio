# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio — النمط الموحد لمشاهد Manim
=================================================
كل مشهد علمي يجب أن يرث من EduaiScene ويستعمل ثوابت هذا الملف.
لا يُسمح بألوان صلبة (#hex) داخل كود المشاهد — THEME هو المصدر الوحيد،
وهو مطابق لـ config/eduai.theme.json (عدّلهما معاً إن غيّرت الهوية).

الهوية v3.0 — Charte graphique EDUAI Learning Édition 2026 :
navy #0D1B2A + gamme orange #FF6B2B + crème #FFF8F0.
الخطوط: Cormorant Garamond (عناوين لاتينية) + DM Sans (متون لاتينية)،
مع Cairo + Tajawal للتغطية العربية — الاختيار تلقائي حسب النص.

متطلب تشغيل أساسي: الخطوط الأربعة مثبتة على النظام
(راجع assets/fonts/README.md) وإلا ظهرت النصوص مربعات.
"""
import re

from manim import *

# ---------------------------------------------------- هوية الحركة (v3.1.0)
# storyboard type charte 2026 — مطابقة لـ config/eduai.theme.json:
# courbe unique ease-out-expo، stagger 6 إطارات، تكبير ≤ 110٪،
# قطع كل 3-5 ث، جينيريك ≤ 90 إطاراً. لا ارتداد في أي حركة.
EASE_OUT_EXPO = rate_functions.ease_out_expo   # المنحنى المعتمد الوحيد
STAGGER_FRAMES = 6        # فاصل التتابع بين عنصر والتالي (إطارات)
ZOOM_MAX = 1.10           # كل تكبير تدريجي ≤ 110٪
CUT_CADENCE = (3.0, 5.0)  # الثواني بين قطعين متتاليين
GENERIC_MAX_FRAMES = 90   # الجينيريك ≤ 3 ث @ 30fps

# ---------------------------------------------------------------- الثيم
# الهوية الرسمية v3.2 — Charte graphique 2026 + storyboard type (navy + orange + crème)
# مطابقة لـ config/eduai.theme.json v3.2.0 (عدّلهما معاً إن غيّرت الهوية)
# v3.2.0: تطهير ألوان الثيم الأول — الترميز العلمي كله داخل اللوحة
THEME = {
    "bg":       "#0D1B2A",   # كحلي 100٪ — خلفية كل المشاهد
    "surface":  "#1A2E4A",   # كحلي 85٪ — البطاقات واللوحات
    "raised":   "#2C4A6E",   # كحلي 65٪ — الأسطح المرفوعة والنص الثانوي
    "primary":  "#FF6B2B",   # برتقالي 100٪ — لون العلامة الأول (نقاط الجذب)
    "secondary": "#FF8C42",  # برتقالي 80٪ — الأسطح النشطة والتوهج الثاني
    "tertiary": "#FFCF8D",   # برتقالي 30٪ — الحدود الناعمة والتسميات الدافئة
    "warning":  "#FFB347",   # برتقالي 60٪ — تنبيه ناعم (v3.2)
    "danger":   "#FF8C42",   # برتقالي 80٪ — إنذار معتدل (v3.2)
    "text":     "#FFFFFF",   # أبيض على الكحلي — تباين 17.4:1 (AAA)
    "muted":    "#C4B5A5",   # رمادي فاتح دافئ — البيانات الوصفية
    # نطاقات المفاهيم — ترميز علمي داخل لغة العلامة (v3.2: لا لون خارج الشارة)
    "biology":  "#FF6B2B",   # برتقالي 100٪
    "geology":  "#FFB347",   # برتقالي 60٪
    "hormone":  "#FFCF8D",   # برتقالي 30٪
    "genetics": "#FF8C42",   # برتقالي 80٪
    "anatomy":  "#C4B5A5",   # رمادي فاتح دافئ
    # gamme charte 2026 — مفاتيح إضافية للمشاهد الجديدة
    "o60":      "#FFB347",   # برتقالي 60٪ — أرقام وسطور على الكحلي (9.8:1)
    "o30":      "#FFCF8D",
    "o10":      "#FFF0E6",   # خلفية الإطارات التربوية على الفاتح
    "creme":    "#FFF8F0",
    "creme2":   "#F5EDE4",
    "gclair":   "#C4B5A5",
    "gris":     "#8A7A6E",
}

# ---------------------------------------------------------------- خطوط
# خطوط المشاهد العربية (التغطية العربية + اللاتينية) — يستوردها القوالب الحالية
FONT_HEADING = "Cairo"            # عناوين عربية
FONT_BODY = "Tajawal"             # متون وتسميات عربية
# خطوط charte 2026 للدروس الفرنسية/الإنجليزية (eduai_learning.html)
FONT_HEADING_LATIN = "Cormorant Garamond"
FONT_BODY_LATIN = "DM Sans"

_AR_RE = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF]")


def is_arabic(text: str) -> bool:
    """True إذا حمل النص محرفاً عربياً واحداً على الأقل."""
    return bool(_AR_RE.search(text or ""))


def heading_font(text: str) -> str:
    """خط العنوان حسب لغة النص: Cormorant Garamond للاتيني، Cairo للعربي."""
    return FONT_HEADING if is_arabic(text) else FONT_HEADING_LATIN


def body_font(text: str) -> str:
    """خط المتن حسب لغة النص: DM Sans للاتيني، Tajawal للعربي."""
    return FONT_BODY if is_arabic(text) else FONT_BODY_LATIN


class EduaiScene(Scene):
    """القاعدة الإلزامية لكل مشاهد الاستوديو: خلفية موحدة + أدوات مساعدة RTL."""

    def setup(self):
        self.camera.background_color = THEME["bg"]

    def play(self, *args, **kwargs):
        """v3.1.0 — هوية الحركة: ease-out-expo هو الافتراضي في كل حركة
        (يُتجاوز فقط بتمرير rate_func= صراحة). لا ارتداد ولا مطاطية."""
        kwargs.setdefault("rate_func", EASE_OUT_EXPO)
        return super().play(*args, **kwargs)

    # ------------------------------------------------------------ أدوات
    def title(self, text: str, color: str | None = None, font_size: int = 46):
        """عنوان أعلى المشهد — Cormorant Garamond للاتيني، Cairo للعربي (v3.0)."""
        t = Text(text, font=heading_font(text), weight=BOLD,
                 color=color or THEME["text"], font_size=font_size)
        return t.to_edge(UP, buff=0.55)

    def term_label(self, ar: str, fr: str, color: str | None = None,
                   font_size: int = 30):
        """تسمية يعلوها سطر أدنى — الخط يُختار آلياً حسب لغة كل سطر."""
        main = Text(ar, font=body_font(ar), weight=BOLD,
                    color=color or THEME["text"], font_size=font_size)
        sub = Text(fr, font=body_font(fr), color=THEME["muted"],
                   font_size=int(font_size * 0.68))
        return VGroup(main, sub).arrange(DOWN, buff=0.12)

    def glass_card(self, content: Mobject, color: str | None = None,
                   padding: float = 0.28, width: float | None = None):
        """بطاقة سطح كحلي معتمة بحد — نمط اللوحات في charte 2026.

        v3.8 anti-slop: الاسم القديم glass_card يُبقى للتوافق الرجعي، لكن
        اللوحة معتمة تماماً (fill_opacity=1.0) — لا شفافية ولا زجاج.
        استعمل panel_card في المشاهد الجديدة.
        """
        color = color or THEME["primary"]
        w = width or content.width + 2 * padding
        h = content.height + 2 * padding
        card = RoundedRectangle(corner_radius=0.22, width=w, height=h,
                                stroke_color=color, stroke_width=1.6,
                                fill_color=THEME["surface"], fill_opacity=1.0)
        return VGroup(card, content.move_to(card))

    # v3.8 — الاسم المعتمد (glass_card يبقى اسماً مهمله للتوافق)
    panel_card = glass_card

    def flow_arrow(self, start, end, color: str | None = None,
                   stroke_width: float = 5.5):
        """سهم انسيابي بلون العلامة (برتقالي 100٪ افتراضياً)."""
        color = color or THEME["primary"]
        return Arrow(start, end, buff=0.12, stroke_width=stroke_width,
                     color=color, max_tip_length_to_length_ratio=0.3
                     ).set_z_index(1)

    def rtl_row(self, *mobjects, buff: float = 0.9):
        """ترتيب أفقي من اليمين إلى اليسار: أول عنصر يصبح في أقصى اليمين.
        هذا اتجاه التسلسل الزمني المعتمد في كل مشاهد الاستوديو."""
        g = VGroup(*mobjects)
        g.arrange(LEFT, buff=buff)
        return g

    def chromosome_dot(self, label: str, ploidy: str, color: str | None = None):
        """خلية دائرية تحمل رمز الصيغة الصبغية (2n أو n) — لوازم المخططات الخلوية."""
        color = color or THEME["genetics"]
        circle = Circle(radius=0.75, stroke_color=color, stroke_width=3.5,
                        fill_color=THEME["raised"], fill_opacity=0.9)
        inner = Text(f"{label}", font=body_font(label), weight=BOLD,
                     color=THEME["text"], font_size=24)
        ploidy_tex = Text(ploidy, font=body_font(ploidy), color=color, font_size=22)
        inner.next_to(circle.get_center(), UP, buff=0.18)
        ploidy_tex.next_to(circle.get_center(), DOWN, buff=0.15)
        return VGroup(circle, inner, ploidy_tex)

    def circuit_node(self, point=ORIGIN, r: float = 0.14,
                     color: str | None = None):
        """عقدة دائرة برتقالية — رمز «النقطة التي تُضاء» في charte 2026.
        عقدة واحدة = فكرة واحدة؛ لا تُستعمل بلا معلومة تحملها."""
        color = color or THEME["primary"]
        return Circle(radius=r, stroke_width=0,
                      fill_color=color, fill_opacity=1).move_to(point)

    def emphasize(self, mobject, times: float = 1.0):
        """إبراز مؤقت حول عنصر — خط محيطي هادئ بلا توهج، بديل أنيق عن الصناديق الصفراء."""
        return Circumscribe(mobject, color=THEME["secondary"],
                            buff=0.12, run_time=times, fade_in=True, fade_out=True)

    # ------------------------------------------------------------ توقيت
    # تذكير بالمعادلة المعتمدة (wpm من config/video.properties.json):
    #   مدة المشهد بالثواني = الكلمات ÷ 130 × 60 + 1.5
    # وزّع run_time وself.wait بحيث يطابق المشهد مدته المقررة ±1 ثانية.
    # charte 2026 · storyboard type v3.1.0: قطع كل 3-5 ث (CUT_CADENCE)،
    # تكبير ≤ 110٪ (ZOOM_MAX)، stagger 6 إطارات — كلها أعلاه كثوابت.
