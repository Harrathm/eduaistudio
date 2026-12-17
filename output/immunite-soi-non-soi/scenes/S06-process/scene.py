# -*- coding: utf-8 -*-
"""
S06 — رد التلحم (agglutination) — Manim Community Edition (EduaiScene)

المصدر العلمي (لا يُخترع شيء):
  output/immunite-soi-non-soi/storyboard.json → S06 (visualDescription / animationNotes / onScreenText / voiceover)
  output/immunite-soi-non-soi/lesson.json → keyTerms (agglutinogène / agglutinine / agglutination / hémagglutination) + misconceptions + facts

التسلسل العلمي الحرفي (RTL: العنصر الأول يميناً):
  1) كريات حمراء حرة تسبح
  2) مستضد التلحم (agglutinogène) على كرية المتبرع يلتقي بالضد المقابل (agglutinine anti-A / anti-B) لدى المستقبل
  3) تتجاذب الكريات وتتكتل كالفيلكروف في عقدة حبيبية تعطّل الدورة وقد تكون مميتة
  4) التصور الخاطئ الشائع (warning) ثم التصحيح (success):
     التلحم لا يحدث بسبب أجسام المتبرع، بل عند لقاء مستضدات المتبرع بأضداد المستقبل.

القواعد الإلزامية: وراثة EduaiScene؛ ألوان THEME فقط (لا hex)؛ FONT_HEADING/FONT_BODY؛
LaggedStart للعناصر المتتابعة؛ Circumscribe على أول عقدة تكتل؛ خلفية كحلية من EduaiScene.
المدة المستهدفة: 23.0 ثانية (690 إطاراً @30fps).
"""
import sys
import pathlib

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "engines" / "manim"))
from eduai_style import EduaiScene, THEME, FONT_HEADING, FONT_BODY  # noqa: E402
from manim import *  # noqa: E402,F403

# ---------- ثوابت بصرية (من THEME فقط — لا ألوان صلبة) ----------
CELL_RADIUS = 0.40
MARKER_RADIUS = 0.10
CELL_COLOR = THEME["danger"]        # الكرية الحمراء (hématie)
MARKER_COLOR = THEME["primary"]     # مستضد التلحم (agglutinogène)
ANTIBODY_COLOR = THEME["warning"]   # ضد التلحم (agglutinine)
VESSEL_COLOR = THEME["muted"]
MARKER_OFFSET = np.array([0.0, CELL_RADIUS * 0.92, 0.0])   # المستضد على سطح الكرية
ANTIBODY_OFFSET = np.array([0.0, 0.34, 0.0])               # الضد يرتبط فوق المستضد
N_CELLS = 8
N_CLUSTER = 4                        # عدد الكريات المتلاحمة (المجموعة المتوافقة)
CLUSTER_GAP = 0.52                   # تباعد التكتل الحبيبي

# نصوص على الشاشة (≤ 12 كلمة لكل عنصر — RTL)
ONSCREEN_RULE = "التلحم: مستضد + ضد مقابل"
PHASE_FREE = "كريات حمراء حرة تسبح"
PHASE_MEET = "مستضد المتبرع يلتقي بالضد المقابل لدى المستقبل"
PHASE_CLUSTER = "تتكتل الكريات في كتل حبيبية"
CLUSTER_SENTENCE = "تتجاذب الكريات وتتكتل كالفيلكروف في عقدة حبيبية تعطّل الدورة وقد تكون مميتة"
WARN_TEXT = "خطأ شائع: التلحم يحدث بسبب أجسام المتبرع"
# 12 كلمة بالضبط — العبارة الإلزامية (التصحيح العلمي للتصور الخاطئ الشائع)
CORRECT_TEXT = "التلحم لا يحدث بسبب أجسام المتبرع بل لقاء مستضدات المتبرع بأضداد المستقبل"


def make_red_cell(radius=CELL_RADIUS):
    """كرية دم حمراء (hématie) — من THEME فقط."""
    return Circle(
        radius=radius,
        stroke_color=CELL_COLOR,
        stroke_width=3.0,
        fill_color=CELL_COLOR,
        fill_opacity=0.22,
    )


def make_antibody(color=ANTIBODY_COLOR):
    """جسم مضاد (agglutinine) بشكل Y — طرفا الربط أسفل، الساق فوق."""
    base = np.array([0.0, 0.34, 0.0])        # القمة (ساق الربط)
    tip_l = np.array([-0.16, 0.02, 0.0])     # طرف الربط الأيسر
    tip_r = np.array([0.16, 0.02, 0.0])      # طرف الربط الأيمن
    stem_top = np.array([0.0, 0.62, 0.0])
    arm_l = Line(base, tip_l, stroke_width=3.2, color=color)
    arm_r = Line(base, tip_r, stroke_width=3.2, color=color)
    stem = Line(base, stem_top, stroke_width=3.2, color=color)
    tips = VGroup(
        Dot(tip_l, radius=0.05, color=color),
        Dot(tip_r, radius=0.05, color=color),
    )
    return VGroup(arm_l, arm_r, stem, tips)


class S06ProcessScene(EduaiScene):
    """S06 — رد التلحم (agglutination) — نطاق biology."""

    def construct(self):
        # ================= العنوان + القاعدة الأساسية =================
        title = self.title("رد التلحم (agglutination)", color=THEME["biology"])
        self.play(Write(title), run_time=1.0)

        subtitle = Text(
            ONSCREEN_RULE, font=FONT_BODY, color=THEME["muted"], font_size=26
        ).next_to(title, DOWN, buff=0.18)
        self.play(FadeIn(subtitle, shift=DOWN * 0.12), run_time=0.5)
        self.wait(0.2)

        # ================= وعاء دموي + كريات حمراء =================
        vessel = RoundedRectangle(
            corner_radius=0.30, width=12.4, height=3.2,
            stroke_color=VESSEL_COLOR, stroke_width=2.0,
            fill_color=THEME["raised"], fill_opacity=0.45,
        ).move_to(np.array([0.0, 0.35, 0.0]))
        self.play(FadeIn(vessel), run_time=0.4)

        # ---------- المرحلة 1: كريات حمراء حرة تسبح ----------
        phase = self._phase(PHASE_FREE)
        self.play(FadeIn(phase), run_time=0.4)

        cells = [make_red_cell() for _ in range(N_CELLS)]
        row = self.rtl_row(*cells, buff=0.55)            # RTL: العنصر الأول يميناً
        row.move_to(vessel.get_center())
        self.play(
            LaggedStart(*[FadeIn(c, scale=0.7) for c in cells], lag_ratio=0.14),
            run_time=1.5,
        )
        # سباحة حرة (Wiggle) قبل الالتقاء
        self.play(
            LaggedStart(
                *[Wiggle(c, scale_value=1.07, rotation_angle=0.05 * PI, n_wiggles=3)
                  for c in cells],
                lag_ratio=0.08,
            ),
            run_time=1.2,
        )

        cluster_cells = cells[:N_CLUSTER]                # المجموعة المتوافقة (اليمين أولاً RTL)

        # ================= المرحلة 2: المستضد ↔ الضد المقابل =================
        self.play(FadeOut(phase), run_time=0.3)
        phase = self._phase(PHASE_MEET)
        self.play(FadeIn(phase), run_time=0.4)

        # مستضد التلحم (agglutinogène) على كريات المتبرع
        markers = []
        for c in cluster_cells:
            m = Circle(radius=MARKER_RADIUS, stroke_width=0,
                       fill_color=MARKER_COLOR, fill_opacity=1.0)
            m.move_to(c.get_center() + MARKER_OFFSET)
            markers.append(m)
        self.play(
            LaggedStart(*[FadeIn(m, scale=0.5) for m in markers], lag_ratio=0.18),
            run_time=1.0,
        )

        # الأجسام المضادة المقابلة (agglutinine anti-A / anti-B) لدى المستقبل — "مفتاح"
        antibodies = []
        for i, m in enumerate(markers):
            ab = make_antibody()
            # موضع انطلاق حرّ حول الكرية قبل الربط
            side = LEFT if i % 2 == 0 else RIGHT
            ab.move_to(m.get_center() + UP * 0.95 + side * 0.55)
            antibodies.append(ab)
        self.play(
            LaggedStart(*[FadeIn(a, scale=0.6) for a in antibodies], lag_ratio=0.18),
            run_time=1.0,
        )

        # ورقة توضيحية (legend) — RTL: المستضد يميناً ثم الضد
        legend_marker = self.term_label(
            "مستضد التلحم", "agglutinogène", color=MARKER_COLOR, font_size=24)
        legend_antibody = self.term_label(
            "ضد مقابل", "agglutinine anti-A / anti-B", color=ANTIBODY_COLOR, font_size=24)
        legend = self.rtl_row(legend_marker, legend_antibody, buff=1.2).scale(0.9)
        legend.move_to(np.array([0.0, -1.75, 0.0]))

        self.wait(0.3)

        # ---- الالتقاء: الضد المقابل يرتبط بمستضد المتبرع ----
        self.play(
            LaggedStart(
                *[a.animate.move_to(m.get_center() + UP * 0.32)
                  for a, m in zip(antibodies, markers)],
                lag_ratio=0.18,
            ),
            FadeIn(legend),
            run_time=1.2,
        )
        self.wait(0.3)

        # ================= المرحلة 3: التجاذب + التكتل كالفيلكروف =================
        self.play(FadeOut(phase), run_time=0.3)
        phase = self._phase(PHASE_CLUSTER)
        self.play(FadeIn(phase), run_time=0.4)

        cluster_center = np.mean([c.get_center() for c in cluster_cells], axis=0)
        # ترتيب التكتل الحبيبي (RTL: أول كرية يميناً داخل العقدة)
        offsets = [
            np.array([+CLUSTER_GAP / 2, +CLUSTER_GAP / 2, 0.0]),  # يمين-أعلى (أولاً)
            np.array([+CLUSTER_GAP / 2, -CLUSTER_GAP / 2, 0.0]),  # يمين-أسفل
            np.array([-CLUSTER_GAP / 2, +CLUSTER_GAP / 2, 0.0]),  # يسار-أعلى
            np.array([-CLUSTER_GAP / 2, -CLUSTER_GAP / 2, 0.0]),  # يسار-أسفل
        ]

        moves = []
        for c, m, a, off in zip(cluster_cells, markers, antibodies, offsets):
            delta = (cluster_center + off) - c.get_center()
            moves.append(AnimationGroup(
                c.animate.shift(delta),
                m.animate.shift(delta),
                a.animate.shift(delta),
            ))
        self.play(LaggedStart(*moves, lag_ratio=0.15), run_time=1.5)

        # Circumscribe على أول عقدة تكتل (الكرية الأولى — يميناً RTL)
        first_node = cluster_cells[0]
        self.play(Circumscribe(first_node, color=THEME["secondary"], buff=0.14, run_time=1.0))

        cluster_label = Text(
            CLUSTER_SENTENCE, font=FONT_BODY, color=THEME["text"], font_size=25,
        ).move_to(np.array([0.0, -2.5, 0.0]))
        self.play(FadeIn(cluster_label, shift=UP * 0.15), run_time=0.5)
        self.wait(0.5)

        # ================= التصور الخاطئ الشائع: warning → success =================
        warn = self._badge(WARN_TEXT, THEME["warning"]).move_to(np.array([0.0, -3.35, 0.0]))
        self.play(FadeIn(warn, scale=0.92), run_time=0.5)
        self.wait(0.6)

        ok = self._badge(CORRECT_TEXT, THEME["secondary"]).move_to(np.array([0.0, -3.35, 0.0]))
        self.play(FadeOut(warn), FadeIn(ok, scale=0.92), run_time=0.5)
        self.wait(0.7)

        # تنفيس بصري + إخراج نظيف (fade out — مطابق للانتقال المعتمد)
        if FINAL_WAIT > 0:
            self.wait(FINAL_WAIT)
        everything = VGroup(
            title, subtitle, vessel, phase, *cells, *markers, *antibodies,
            legend, cluster_label, ok,
        )
        self.play(FadeOut(everything), run_time=0.6)

    # ------------------------------------------------------------------ helpers
    def _phase(self, text: str) -> Text:
        t = Text(text, font=FONT_HEADING, color=THEME["primary"],
                 font_size=30, weight=BOLD)
        t.move_to(np.array([0.0, 2.35, 0.0]))
        return t

    def _badge(self, text: str, color: str) -> VGroup:
        label = Text(text, font=FONT_BODY, color=THEME["text"], font_size=25)
        return self.glass_card(label, color=color, padding=0.26)


# حشو الزمن الفعلي لضبط المدة على 23.0 ث (مقيس عبر ffprobe بعد الرندر: 16.93 ث + هذا الحشو)
FINAL_WAIT = 6.1
