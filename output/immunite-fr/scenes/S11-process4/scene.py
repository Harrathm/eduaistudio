# -*- coding: utf-8 -*-
"""
S11 — Effectrice humorale : neutraliser puis digérer (Manim CE)
Plasmocyte produisant jusqu'à 5 000 anticorps/s -> complexe immun sur la bactérie ->
complément perçant des pores -> opsonisation par fragment Fc -> phagocytose.
Durée cible : 24.5 s (direction LTR).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "engines" / "manim"))

from manim import *  # noqa: F403
from eduai_style import EduaiScene, THEME, FONT_BODY  # noqa: E402


def make_y_antibody(color=THEME["primary"], scale_factor=0.32):
    """Construit un anticorps en forme de Y."""
    stem = Line([0, -0.8, 0], [0, 0, 0], stroke_color=color, stroke_width=5)
    left_arm = Line([0, 0, 0], [-0.55, 0.75, 0], stroke_color=color, stroke_width=5)
    right_arm = Line([0, 0, 0], [0.55, 0.75, 0], stroke_color=color, stroke_width=5)
    return VGroup(stem, left_arm, right_arm).scale(scale_factor)


class S11ProcessScene(EduaiScene):
    """Phase effectrice humorale : complexe immun, complément et opsonisation."""

    def construct(self):
        # 1) Titre (1.2 s)
        title = self.title("Effectrice humorale : neutraliser puis digérer", color=THEME["biology"])
        self.play(Write(title), run_time=1.2)

        # 2) Plasmocyte usine + compteur 0 -> 5000 anticorps/s (5.5 s)
        plasmo = Ellipse(
            width=2.3, height=1.8,
            stroke_color=THEME["secondary"], stroke_width=3.5,
            fill_color=THEME["raised"], fill_opacity=0.92,
        ).move_to([-4.6, 0.35, 0])
        plasmo_nuc = Circle(
            radius=0.38,
            stroke_color=THEME["tertiary"], stroke_width=2,
            fill_color=THEME["surface"], fill_opacity=0.95,
        ).move_to(plasmo.get_center() + LEFT * 0.45)
        plasmo_lbl = Text("Plasmocyte", font=FONT_BODY, weight=BOLD, color=THEME["secondary"], font_size=22).next_to(plasmo, DOWN, buff=0.22)

        ab_tracker = ValueTracker(0)
        ab_num = Text("0000", font=FONT_BODY, weight=BOLD, font_size=30, color=THEME["primary"])
        ab_unit = Text(" anticorps / s", font=FONT_BODY, color=THEME["text"], font_size=22)
        ab_counter = VGroup(ab_num, ab_unit).arrange(RIGHT, buff=0.16).next_to(plasmo, UP, buff=0.25)

        def _update_ab(m):
            val = int(round(ab_tracker.get_value()))
            new_m = Text(f"{val}", font=FONT_BODY, weight=BOLD, font_size=30, color=THEME["primary"]).move_to(m, aligned_edge=RIGHT)
            m.become(new_m)

        ab_num.add_updater(_update_ab)

        self.play(
            FadeIn(plasmo, scale=0.85), FadeIn(plasmo_nuc), FadeIn(plasmo_lbl),
            FadeIn(ab_counter),
            run_time=1.2,
        )

        # Cascade d'anticorps éjectés vers la droite
        cascade = VGroup(*[
            make_y_antibody(THEME["primary"], 0.28).move_to([-3.2 + (i % 3) * 0.45, 0.75 - (i // 3) * 0.45, 0]).rotate(-PI / 2)
            for i in range(6)
        ])
        self.play(
            LaggedStart(*[FadeIn(a, shift=RIGHT * 0.6) for a in cascade], lag_ratio=0.14),
            ab_tracker.animate.set_value(5000),
            run_time=2.6,
        )
        self.play(self.emphasize(ab_counter, times=0.8))

        # 3) Bactérie + Complexe immun au centre (5.5 s)
        bact = RoundedRectangle(
            corner_radius=0.65, width=2.4, height=1.35,
            stroke_color=THEME["danger"], stroke_width=4,
            fill_color=THEME["surface"], fill_opacity=0.92,
        ).move_to([-0.2, 0.35, 0])
        bact_lbl = Text("Bactérie", font=FONT_BODY, weight=BOLD, color=THEME["danger"], font_size=22).next_to(bact, DOWN, buff=0.48)

        step1 = Text(
            "1. Complexe immun : les anticorps neutralisent l'antigène",
            font=FONT_BODY, color=THEME["primary"], font_size=22,
        ).to_edge(DOWN, buff=0.55)

        self.play(
            FadeIn(bact, scale=0.8), FadeIn(bact_lbl),
            FadeIn(step1, shift=UP * 0.15),
            FadeOut(cascade),
            run_time=1.4,
        )

        # Anticorps verrouillés sur la bactérie
        bound_abs = VGroup(
            make_y_antibody(THEME["primary"], 0.32).rotate(PI).move_to(bact.get_top() + UP * 0.26 + LEFT * 0.45),
            make_y_antibody(THEME["primary"], 0.32).rotate(PI).move_to(bact.get_top() + UP * 0.26 + RIGHT * 0.45),
            make_y_antibody(THEME["primary"], 0.32).rotate(-PI / 2).move_to(bact.get_left() + LEFT * 0.26),
            make_y_antibody(THEME["primary"], 0.32).rotate(0).move_to(bact.get_bottom() + DOWN * 0.26 + LEFT * 0.5),
        )
        ci_lbl = Text("Complexe immun", font=FONT_BODY, weight=BOLD, color=THEME["primary"], font_size=20).next_to(bound_abs[0], UP, buff=0.25).shift(RIGHT * 0.45)

        self.play(
            LaggedStart(*[FadeIn(a, scale=0.7) for a in bound_abs], lag_ratio=0.18),
            FadeIn(ci_lbl),
            run_time=2.2,
        )
        self.wait(0.8)

        # 4) Complément : perforation de la membrane (4.5 s)
        pores = VGroup(*[
            Circle(radius=0.11, stroke_color=THEME["warning"], stroke_width=3.5, fill_color=THEME["bg"], fill_opacity=1.0).move_to(pos)
            for pos in [
                bact.get_top() + LEFT * 0.1,
                bact.get_bottom() + RIGHT * 0.35,
                bact.get_top() + RIGHT * 0.7 + DOWN * 0.2,
            ]
        ])
        comp_lbl = Text("Complément (pores)", font=FONT_BODY, weight=BOLD, color=THEME["warning"], font_size=20).next_to(bact, RIGHT, buff=0.3).shift(UP * 0.65)
        step2 = Text(
            "2. Activation du complément : formation de pores mortels",
            font=FONT_BODY, color=THEME["warning"], font_size=22,
        ).to_edge(DOWN, buff=0.55)

        self.play(
            ReplacementTransform(step1, step2),
            LaggedStart(*[Create(p) for p in pores], lag_ratio=0.22),
            FadeIn(comp_lbl, shift=UP * 0.1),
            run_time=2.2,
        )
        self.play(bact.animate.set_stroke(color=THEME["warning"], width=3), run_time=0.8)
        self.wait(0.5)

        # 5) Opsonisation par le fragment Fc -> Phagocytose par macrophage (6.0 s)
        mac = Ellipse(
            width=2.6, height=2.1,
            stroke_color=THEME["secondary"], stroke_width=3.5,
            fill_color=THEME["raised"], fill_opacity=0.9,
        ).move_to([4.25, 0.35, 0])
        mac_lbl = Text("Macrophage", font=FONT_BODY, weight=BOLD, color=THEME["secondary"], font_size=22).next_to(mac, DOWN, buff=0.25)
        fc_arrow = self.flow_arrow(bact.get_right() + RIGHT * 0.2, mac.get_left() + LEFT * 0.1, color=THEME["secondary"])
        opso_lbl = Text("Opsonisation (Fc)", font=FONT_BODY, color=THEME["secondary"], font_size=19).next_to(fc_arrow, DOWN, buff=0.2)

        step3 = Text(
            "3. Opsonisation : le fragment Fc accélère la phagocytose",
            font=FONT_BODY, color=THEME["secondary"], font_size=22,
        ).to_edge(DOWN, buff=0.55)

        self.play(
            ReplacementTransform(step2, step3),
            FadeOut(comp_lbl),
            FadeIn(mac, scale=0.85), FadeIn(mac_lbl),
            Create(fc_arrow), FadeIn(opso_lbl),
            run_time=1.8,
        )
        complex_grp = VGroup(bact, bound_abs, pores)
        self.play(
            FadeOut(bact_lbl), FadeOut(ci_lbl),
            complex_grp.animate.move_to(mac.get_center()).scale(0.55),
            run_time=2.0,
        )
        self.play(FadeOut(complex_grp), self.emphasize(mac, times=0.8), run_time=1.4)
        self.wait(4.9)

        # Nettoyage (0.7 s)
        ab_num.clear_updaters()
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.7)
