# -*- coding: utf-8 -*-
"""
S09 — Induction : présentation et coopération (Manim CE)
Organes lymphoïdes secondaires : macrophage (CPAg) présente le peptide + HLA II
au TCR d'un LT4 complémentaire ; IL1 active le LT4 ; IL2 amplifie LB, LT4 et LT8.
Durée cible : 26.5 s (direction LTR).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "engines" / "manim"))

from manim import *  # noqa: F403
from eduai_style import EduaiScene, THEME, FONT_BODY  # noqa: E402


class S09ProcessScene(EduaiScene):
    """Phase d'induction : présentation de l'antigène et coopération cellulaire."""

    def construct(self):
        # 1) Titre (1.5 s)
        title = self.title("Induction : présentation et coopération", color=THEME["biology"])
        subtitle = Text(
            "Organes lymphoïdes secondaires (rate, ganglions)",
            font=FONT_BODY, color=THEME["muted"], font_size=24,
        ).next_to(title, DOWN, buff=0.18)
        self.play(Write(title), FadeIn(subtitle, shift=UP * 0.15), run_time=1.3)

        # 2) Macrophage (CPAg) à gauche + Antigène entrant (4.0 s)
        mac_body = Ellipse(
            width=2.6, height=2.1,
            stroke_color=THEME["secondary"], stroke_width=3.5,
            fill_color=THEME["raised"], fill_opacity=0.92,
        ).shift(LEFT * 4.5 + DOWN * 0.15)
        mac_nuc = Ellipse(
            width=0.85, height=0.65,
            stroke_color=THEME["tertiary"], stroke_width=2,
            fill_color=THEME["surface"], fill_opacity=0.95,
        ).move_to(mac_body.get_center() + LEFT * 0.45 + DOWN * 0.1)
        mac_label = Text(
            "Macrophage (CPAg)", font=FONT_BODY, weight=BOLD,
            color=THEME["secondary"], font_size=22,
        ).next_to(mac_body, DOWN, buff=0.25)

        antigen = Star(
            n=6, outer_radius=0.35, inner_radius=0.18,
            stroke_color=THEME["danger"], stroke_width=2.5,
            fill_color=THEME["danger"], fill_opacity=0.85,
        ).move_to(mac_body.get_left() + LEFT * 1.15 + UP * 0.4)
        ag_label = Text(
            "Antigène", font=FONT_BODY, color=THEME["danger"], font_size=20,
        ).next_to(antigen, UP, buff=0.15)

        self.play(
            FadeIn(mac_body, scale=0.85), FadeIn(mac_nuc), FadeIn(mac_label),
            FadeIn(antigen, scale=0.8), FadeIn(ag_label),
            run_time=1.4,
        )

        # Ingestion de l'antigène
        step1 = Text(
            "1. Phagocytose et digestion en peptides",
            font=FONT_BODY, color=THEME["text"], font_size=22,
        ).to_edge(DOWN, buff=0.55)
        self.play(
            FadeIn(step1, shift=UP * 0.15),
            antigen.animate.move_to(mac_body.get_center() + RIGHT * 0.2).scale(0.65),
            FadeOut(ag_label),
            run_time=1.8,
        )
        self.wait(0.6)

        # 3) Présentation HLA II + peptide (4.0 s)
        hla_rect = RoundedRectangle(
            corner_radius=0.06, width=0.45, height=0.26,
            stroke_color=THEME["primary"], stroke_width=2.5,
            fill_color=THEME["primary"], fill_opacity=0.3,
        ).move_to(mac_body.get_right() + RIGHT * 0.12)
        peptide_dot = Triangle(
            stroke_color=THEME["danger"], stroke_width=2,
            fill_color=THEME["danger"], fill_opacity=0.95,
        ).scale(0.14).move_to(hla_rect.get_right() + RIGHT * 0.06)
        hla_lbl = Text(
            "HLA II + peptide", font=FONT_BODY, color=THEME["primary"], font_size=19,
        ).next_to(hla_rect, UP, buff=0.52).shift(LEFT * 0.25)

        step2 = Text(
            "2. Exposition du complexe HLA II – peptide",
            font=FONT_BODY, color=THEME["text"], font_size=22,
        ).to_edge(DOWN, buff=0.55)

        self.play(
            ReplacementTransform(step1, step2),
            FadeOut(antigen),
            Create(hla_rect), FadeIn(peptide_dot, scale=0.7), FadeIn(hla_lbl),
            run_time=1.8,
        )
        self.wait(1.6)

        # 4) LT4 et double reconnaissance (4.5 s)
        lt4_circle = Circle(
            radius=0.88,
            stroke_color=THEME["primary"], stroke_width=3.5,
            fill_color=THEME["raised"], fill_opacity=0.92,
        ).move_to(LEFT * 0.35 + DOWN * 0.15)
        lt4_txt = Text("LT4", font=FONT_BODY, weight=BOLD, color=THEME["text"], font_size=28).move_to(lt4_circle)
        tcr_arm = Line(
            lt4_circle.get_left() + LEFT * 0.45, lt4_circle.get_left(),
            stroke_color=THEME["primary"], stroke_width=5,
        )
        cd4_arm = Line(
            lt4_circle.get_left() + LEFT * 0.35 + DOWN * 0.25,
            lt4_circle.get_left() + DOWN * 0.25,
            stroke_color=THEME["tertiary"], stroke_width=4,
        )
        tcr_lbl = Text("TCR + CD4", font=FONT_BODY, color=THEME["primary"], font_size=18).next_to(cd4_arm, DOWN, buff=0.35)
        lt4_group = VGroup(lt4_circle, lt4_txt, tcr_arm, cd4_arm)

        step3 = Text(
            "3. Double reconnaissance (TCR – peptide + HLA II)",
            font=FONT_BODY, color=THEME["text"], font_size=22,
        ).to_edge(DOWN, buff=0.55)

        self.play(
            ReplacementTransform(step2, step3),
            FadeIn(lt4_group, shift=LEFT * 1.1),
            run_time=1.5,
        )
        self.play(
            lt4_group.animate.shift(LEFT * 1.1),
            FadeIn(tcr_lbl.shift(LEFT * 1.1)),
            run_time=1.2,
        )
        self.play(self.emphasize(VGroup(hla_rect, peptide_dot, tcr_arm), times=1.0))

        # 5) Sécrétion IL1 puis IL2 vers LB, LT4, LT8 (9.0 s)
        il1_dots = VGroup(*[
            Dot(radius=0.07, color=THEME["warning"]).move_to(
                mac_body.get_top() + RIGHT * (0.4 + 0.25 * i) + DOWN * 0.1
            )
            for i in range(4)
        ])
        il1_lbl = Text("IL1", font=FONT_BODY, weight=BOLD, color=THEME["warning"], font_size=24).next_to(il1_dots, UP, buff=0.2)
        il1_arrow = self.flow_arrow(
            mac_body.get_top() + RIGHT * 0.8 + UP * 0.05,
            lt4_group[0].get_top() + LEFT * 0.2 + UP * 0.05,
            color=THEME["warning"], stroke_width=4,
        )

        step4 = Text(
            "4. Activation des LT4 par IL1 → libération d'IL2",
            font=FONT_BODY, color=THEME["warning"], font_size=22,
        ).to_edge(DOWN, buff=0.55)

        self.play(
            ReplacementTransform(step3, step4),
            LaggedStart(*[FadeIn(d, scale=0.6) for d in il1_dots], lag_ratio=0.15),
            Create(il1_arrow), FadeIn(il1_lbl),
            run_time=1.6,
        )
        self.play(
            lt4_group[0].animate.set_stroke(color=THEME["secondary"], width=5),
            self.emphasize(lt4_group[0], times=0.9),
            run_time=1.2,
        )

        # Cibles à droite : LB, LT4, LT8
        def make_target(name, sub, col):
            c = Circle(radius=0.58, stroke_color=col, stroke_width=3, fill_color=THEME["raised"], fill_opacity=0.92)
            t = Text(name, font=FONT_BODY, weight=BOLD, color=THEME["text"], font_size=22).move_to(c)
            s = Text(sub, font=FONT_BODY, color=col, font_size=17).next_to(c, RIGHT, buff=0.22)
            return VGroup(c, t, s)

        lb_t = make_target("LB", "RIMH (anticorps)", THEME["secondary"])
        lt4_t = make_target("LT4", "LTa (auxiliaires)", THEME["primary"])
        lt8_t = make_target("LT8", "RIMC (LTc)", THEME["anatomy"])
        targets = VGroup(lb_t, lt4_t, lt8_t).arrange(DOWN, buff=0.45, aligned_edge=LEFT).to_edge(RIGHT, buff=0.85).shift(DOWN * 0.15)

        il2_arrows = VGroup(*[
            self.flow_arrow(lt4_group[0].get_right() + RIGHT * 0.1, t[0].get_left() + LEFT * 0.1, color=THEME["primary"], stroke_width=4.5)
            for t in targets
        ])
        il2_badge = self.glass_card(
            Text("IL2", font=FONT_BODY, weight=BOLD, color=THEME["primary"], font_size=24),
            color=THEME["primary"], padding=0.16,
        ).next_to(il2_arrows[0], UP, buff=0.22).shift(LEFT * 0.4)

        step5 = Text(
            "5. Coopération cellulaire : IL2 amplifie LB, LT4 et LT8",
            font=FONT_BODY, color=THEME["secondary"], font_size=22,
        ).to_edge(DOWN, buff=0.55)

        self.play(
            ReplacementTransform(step4, step5),
            LaggedStart(*[Create(a) for a in il2_arrows], lag_ratio=0.2),
            FadeIn(il2_badge, scale=0.85),
            LaggedStart(*[FadeIn(t, shift=RIGHT * 0.25) for t in targets], lag_ratio=0.22),
            run_time=2.6,
        )
        self.wait(1.6)
        self.play(
            LaggedStart(*[self.emphasize(t[0], times=0.65) for t in targets], lag_ratio=0.2),
            run_time=1.8,
        )
        self.wait(4.6)

        # Clôture propre (0.8 s)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
