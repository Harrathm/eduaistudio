# -*- coding: utf-8 -*-
"""
S14 — Allergie : la fausse alerte (Manim CE)
1er contact : allergène -> LB -> plasmocyte -> IgE sur mastocytes (sensibilisation).
2ème contact : allergène ponte deux IgE -> dégranulation d'histamine -> symptômes
(vasodilatation, mucus/asthme, choc anaphylactique) + badge ≈ 10 % population.
Durée cible : 24.0 s (direction LTR).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "engines" / "manim"))

from manim import *  # noqa: F403
from eduai_style import EduaiScene, THEME, FONT_BODY  # noqa: E402


def make_ige(color=THEME["tertiary"], scale_factor=0.3):
    stem = Line([0, -0.7, 0], [0, 0, 0], stroke_color=color, stroke_width=4.5)
    l_arm = Line([0, 0, 0], [-0.45, 0.65, 0], stroke_color=color, stroke_width=4.5)
    r_arm = Line([0, 0, 0], [0.45, 0.65, 0], stroke_color=color, stroke_width=4.5)
    return VGroup(stem, l_arm, r_arm).scale(scale_factor)


class S14ProcessScene(EduaiScene):
    """Mécanisme en deux contacts de la réaction allergique."""

    def construct(self):
        # 1) Titre + badge 10 % (1.4 s)
        title = self.title("Allergie : la fausse alerte", color=THEME["warning"])
        stat_badge = self.glass_card(
            Text("≈ 10 % de la population", font=FONT_BODY, weight=BOLD, color=THEME["warning"], font_size=19),
            color=THEME["warning"], padding=0.14,
        ).to_corner(UR, buff=0.45)
        self.play(Write(title), FadeIn(stat_badge, scale=0.85), run_time=1.3)

        # ==================== PHASE 1 : 1er contact (9.5 s) ====================
        p1_banner = Text(
            "1er contact : sensibilisation (sans symptômes)",
            font=FONT_BODY, weight=BOLD, color=THEME["primary"], font_size=24,
        ).next_to(title, DOWN, buff=0.22)
        self.play(FadeIn(p1_banner, shift=UP * 0.1), run_time=0.8)

        allergen1 = Star(
            n=7, outer_radius=0.34, inner_radius=0.18,
            stroke_color=THEME["warning"], stroke_width=2.5,
            fill_color=THEME["warning"], fill_opacity=0.85,
        ).move_to([-5.1, 0.1, 0])
        al1_lbl = Text("Allergène", font=FONT_BODY, color=THEME["warning"], font_size=20).next_to(allergen1, DOWN, buff=0.22)

        lb = Circle(radius=0.58, stroke_color=THEME["primary"], stroke_width=3, fill_color=THEME["raised"], fill_opacity=0.92).move_to([-2.4, 0.1, 0])
        lb_lbl = Text("LB : Plasmocyte", font=FONT_BODY, weight=BOLD, color=THEME["primary"], font_size=19).next_to(lb, DOWN, buff=0.22)

        a1 = self.flow_arrow([-4.6, 0.1, 0], [-3.1, 0.1, 0], color=THEME["warning"])
        a2 = self.flow_arrow([-1.7, 0.1, 0], [-0.2, 0.1, 0], color=THEME["tertiary"])

        ige_grp = VGroup(
            make_ige(THEME["tertiary"], 0.34).move_to([0.35, 0.45, 0]),
            make_ige(THEME["tertiary"], 0.34).move_to([0.35, -0.25, 0]),
        )
        ige_lbl = Text("IgE", font=FONT_BODY, weight=BOLD, color=THEME["tertiary"], font_size=22).next_to(ige_grp, DOWN, buff=0.25)

        mast = Circle(
            radius=1.05,
            stroke_color=THEME["secondary"], stroke_width=3.5,
            fill_color=THEME["raised"], fill_opacity=0.92,
        ).move_to([3.8, 0.1, 0])
        mast_lbl = Text("Mastocyte", font=FONT_BODY, weight=BOLD, color=THEME["secondary"], font_size=22).next_to(mast, DOWN, buff=0.24)
        granules = VGroup(*[
            Dot(radius=0.09, color=THEME["danger"]).move_to(mast.get_center() + [dx, dy, 0])
            for dx, dy in [(-0.4, 0.35), (0.35, 0.4), (0.0, -0.1), (-0.45, -0.35), (0.4, -0.3), (0.05, 0.55)]
        ])
        hist_hint = Text("Histamine", font=FONT_BODY, color=THEME["danger"], font_size=17).move_to(mast.get_center() + DOWN * 0.65)

        self.play(
            FadeIn(allergen1, scale=0.8), FadeIn(al1_lbl),
            Create(a1), FadeIn(lb, scale=0.85), FadeIn(lb_lbl),
            run_time=1.8,
        )
        self.play(
            Create(a2),
            FadeIn(ige_grp, scale=0.7), FadeIn(ige_lbl),
            FadeIn(mast, scale=0.85), FadeIn(granules), FadeIn(mast_lbl), FadeIn(hist_hint),
            run_time=2.2,
        )

        # Fixation des IgE sur les récepteurs du mastocyte
        a3 = self.flow_arrow([0.9, 0.1, 0], [2.4, 0.1, 0], color=THEME["tertiary"])
        ige_bound_1 = make_ige(THEME["tertiary"], 0.34).rotate(PI / 4).move_to(mast.get_top() + LEFT * 0.72 + UP * 0.08)
        ige_bound_2 = make_ige(THEME["tertiary"], 0.34).rotate(-PI / 4).move_to(mast.get_top() + RIGHT * 0.72 + UP * 0.08)
        self.play(
            Create(a3),
            Transform(ige_grp[0], ige_bound_1),
            Transform(ige_grp[1], ige_bound_2),
            run_time=2.0,
        )
        self.play(self.emphasize(mast, times=0.8))
        self.wait(0.8)

        # ==================== PHASE 2 : 2ème contact (11.5 s) ====================
        phase1_left = VGroup(allergen1, al1_lbl, a1, lb, lb_lbl, a2, ige_lbl, a3)
        p2_banner = Text(
            "2ème contact : dégranulation et réaction allergique",
            font=FONT_BODY, weight=BOLD, color=THEME["danger"], font_size=24,
        ).next_to(title, DOWN, buff=0.22)

        self.play(
            FadeOut(phase1_left),
            ReplacementTransform(p1_banner, p2_banner),
            VGroup(mast, granules, mast_lbl, hist_hint, ige_grp).animate.move_to([-3.2, -0.1, 0]),
            run_time=1.8,
        )

        # Second allergène ponte deux IgE
        allergen2 = Star(
            n=7, outer_radius=0.3, inner_radius=0.16,
            stroke_color=THEME["warning"], stroke_width=2.5,
            fill_color=THEME["warning"], fill_opacity=0.95,
        ).move_to([-3.2, 2.0, 0])
        al2_lbl = Text("2ème contact", font=FONT_BODY, color=THEME["warning"], font_size=19).next_to(allergen2, LEFT, buff=0.22)

        self.play(FadeIn(allergen2, scale=0.8), FadeIn(al2_lbl), run_time=0.9)
        self.play(
            allergen2.animate.move_to(mast.get_top() + UP * 0.38),
            FadeOut(al2_lbl),
            run_time=1.3,
        )

        # Dégranulation : particules d'histamine jaillissent vers la droite
        burst = VGroup(*[
            Dot(radius=0.09, color=THEME["danger"]).move_to(mast.get_center() + [dx, dy, 0])
            for dx, dy in [(1.5, 0.9), (1.8, 0.35), (1.7, -0.2), (1.4, -0.85), (2.1, 0.65), (2.0, -0.55)]
        ])
        hist_release_lbl = Text("Libération d'histamine", font=FONT_BODY, weight=BOLD, color=THEME["danger"], font_size=21).move_to([-0.3, 1.35, 0])
        arr_hist = self.flow_arrow([-1.8, -0.1, 0], [0.6, -0.1, 0], color=THEME["danger"])

        self.play(
            mast.animate.set_stroke(color=THEME["danger"], width=4.5),
            ReplacementTransform(granules, burst),
            Create(arr_hist),
            FadeIn(hist_release_lbl, shift=UP * 0.1),
            run_time=2.0,
        )

        # Symptômes à droite
        symp1 = self.glass_card(Text("Vasodilatation & rougeurs", font=FONT_BODY, color=THEME["text"], font_size=21), color=THEME["warning"], padding=0.18, width=4.3)
        symp2 = self.glass_card(Text("Sécrétion de mucus & asthme", font=FONT_BODY, color=THEME["text"], font_size=21), color=THEME["warning"], padding=0.18, width=4.3)
        symp3 = self.glass_card(Text("Choc anaphylactique (grave)", font=FONT_BODY, weight=BOLD, color=THEME["danger"], font_size=21), color=THEME["danger"], padding=0.18, width=4.3)
        symps = VGroup(symp1, symp2, symp3).arrange(DOWN, buff=0.35).move_to([3.35, -0.1, 0])

        self.play(
            LaggedStart(*[FadeIn(s, shift=RIGHT * 0.25) for s in symps], lag_ratio=0.28),
            run_time=2.2,
        )
        self.play(self.emphasize(symp3, times=0.9))
        self.wait(4.3)

        # Nettoyage (0.7 s)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.7)
