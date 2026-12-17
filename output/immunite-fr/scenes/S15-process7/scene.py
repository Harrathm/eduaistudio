# -*- coding: utf-8 -*-
"""
S15 — VIH : le pirate des LT4 (Manim CE)
Étapes du mode d'action du VIH (doc.5 p.333) : fixation CD4 -> 2 ARN + transcriptase
reverse -> ADN viral -> intégration provirus -> bourgeonnement -> chute des LT4 -> SIDA.
Durée cible : 26.5 s (direction LTR).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "engines" / "manim"))

from manim import *  # noqa: F403
from eduai_style import EduaiScene, THEME, FONT_BODY  # noqa: E402


def make_hiv(scale_factor=0.55):
    """Particule VIH : enveloppe, spicules, 2 brins ARN + transcriptase reverse."""
    env = Circle(radius=0.72, stroke_color=THEME["danger"], stroke_width=3, fill_color=THEME["surface"], fill_opacity=0.95)
    rna1 = Arc(radius=0.22, start_angle=0, angle=PI, stroke_color=THEME["warning"], stroke_width=3.5).shift(LEFT * 0.14)
    rna2 = Arc(radius=0.22, start_angle=PI, angle=PI, stroke_color=THEME["warning"], stroke_width=3.5).shift(RIGHT * 0.14)
    rt = Dot(radius=0.09, color=THEME["primary"]).shift(DOWN * 0.22)
    return VGroup(env, rna1, rna2, rt).scale(scale_factor)


class S15ProcessScene(EduaiScene):
    """Mode d'action du VIH sur les LT4 et effondrement immunitaire."""

    def construct(self):
        # 1) Titre (1.3 s)
        title = self.title("VIH : le pirate des LT4", color=THEME["danger"])
        sub = Text("Rétrovirus identifié en 1983 — 2 ARN + transcriptase reverse", font=FONT_BODY, color=THEME["muted"], font_size=21).next_to(title, DOWN, buff=0.16)
        self.play(Write(title), FadeIn(sub, shift=UP * 0.1), run_time=1.3)

        # 2) Virion VIH à gauche + LT4 au centre (4.5 s)
        hiv = make_hiv(0.7).move_to([-5.2, 0.35, 0])
        hiv_lbl = Text("VIH", font=FONT_BODY, weight=BOLD, color=THEME["danger"], font_size=22).next_to(hiv, UP, buff=0.2)

        lt4 = RoundedRectangle(
            corner_radius=1.1, width=4.8, height=2.75,
            stroke_color=THEME["primary"], stroke_width=3.5,
            fill_color=THEME["raised"], fill_opacity=0.9,
        ).move_to([-1.2, -0.35, 0])
        lt4_lbl = Text("Lymphocyte T4", font=FONT_BODY, weight=BOLD, color=THEME["primary"], font_size=22).next_to(lt4, DOWN, buff=0.22)
        cd4 = RoundedRectangle(
            corner_radius=0.06, width=0.28, height=0.45,
            stroke_color=THEME["secondary"], stroke_width=2.5,
            fill_color=THEME["secondary"], fill_opacity=0.4,
        ).move_to(lt4.get_left() + LEFT * 0.08 + UP * 0.2)
        cd4_lbl = Text("CD4", font=FONT_BODY, weight=BOLD, color=THEME["secondary"], font_size=18).next_to(cd4, DOWN, buff=0.14)

        nuc = Circle(
            radius=0.95,
            stroke_color=THEME["tertiary"], stroke_width=2.5,
            fill_color=THEME["surface"], fill_opacity=0.95,
        ).move_to(lt4.get_center() + RIGHT * 0.65)
        chrom = Line(
            nuc.get_left() + RIGHT * 0.25, nuc.get_right() + LEFT * 0.25,
            stroke_color=THEME["text"], stroke_width=4,
        )
        nuc_lbl = Text("Noyau (ADN)", font=FONT_BODY, color=THEME["tertiary"], font_size=17).next_to(nuc, DOWN, buff=0.12)

        self.play(
            FadeIn(hiv, scale=0.8), FadeIn(hiv_lbl),
            FadeIn(lt4, scale=0.9), FadeIn(lt4_lbl),
            Create(cd4), FadeIn(cd4_lbl),
            FadeIn(nuc), Create(chrom), FadeIn(nuc_lbl),
            run_time=2.0,
        )

        # Étape 1-3 : Fixation sur CD4 et pénétration ARN + transcriptase reverse
        step = Text("1–3. Fixation sur CD4 et entrée de l'ARN viral", font=FONT_BODY, color=THEME["warning"], font_size=21).to_edge(DOWN, buff=0.45)
        self.play(
            FadeIn(step, shift=UP * 0.1),
            hiv.animate.move_to(cd4.get_left() + LEFT * 0.35),
            FadeOut(hiv_lbl),
            run_time=1.8,
        )

        rna_in = VGroup(
            Arc(radius=0.2, start_angle=0, angle=PI, stroke_color=THEME["warning"], stroke_width=4),
            Text("ARN + RT", font=FONT_BODY, color=THEME["warning"], font_size=17),
        ).arrange(DOWN, buff=0.08).move_to(lt4.get_left() + RIGHT * 1.15 + UP * 0.25)

        self.play(FadeOut(hiv), FadeIn(rna_in, scale=0.7), run_time=1.3)

        # Étape 4-6 : Transcriptase reverse (ARN -> ADN) et intégration provirus
        step46 = Text("4–6. Transcription inverse (ARN en ADN) et provirus", font=FONT_BODY, color=THEME["primary"], font_size=21).to_edge(DOWN, buff=0.45)
        dna_viral = Line(LEFT * 0.35, RIGHT * 0.35, stroke_color=THEME["danger"], stroke_width=5).move_to(nuc.get_center())
        provirus_lbl = Text("Provirus intégré", font=FONT_BODY, weight=BOLD, color=THEME["danger"], font_size=18).next_to(nuc, UP, buff=0.14)

        self.play(ReplacementTransform(step, step46), run_time=0.8)
        self.play(
            rna_in.animate.move_to(nuc.get_center()).scale(0.6),
            run_time=1.5,
        )
        self.play(
            FadeOut(rna_in),
            Create(dna_viral), FadeIn(provirus_lbl),
            self.emphasize(nuc, times=0.9),
            run_time=1.8,
        )

        # Étape 7-9 : Bourgeonnement et destruction des LT4
        step79 = Text("7–9. Bourgeonnement de nouveaux VIH et destruction du LT4", font=FONT_BODY, color=THEME["danger"], font_size=21).to_edge(DOWN, buff=0.45)
        buds = VGroup(*[
            make_hiv(0.42).move_to(lt4.get_top() + [dx, 0.55, 0])
            for dx in [-1.1, 0.0, 1.1]
        ])
        self.play(
            ReplacementTransform(step46, step79),
            LaggedStart(*[FadeIn(b, shift=UP * 0.45) for b in buds], lag_ratio=0.25),
            lt4.animate.set_stroke(color=THEME["danger"], opacity=0.45).set_fill(opacity=0.35),
            run_time=2.6,
        )

        # Courbe décroissante des LT4 à droite (4.5 s)
        ax = Axes(
            x_range=[0, 10, 2], y_range=[0, 10, 2],
            x_length=3.9, y_length=2.3,
            axis_config={"color": THEME["muted"], "include_numbers": False, "stroke_width": 2},
        ).move_to([4.15, 0.55, 0])
        curve = ax.plot(lambda x: 8.8 * np.exp(-0.24 * x), x_range=[0.2, 9.5], color=THEME["danger"], stroke_width=4.5)
        ax_title = Text("Taux de LT4 (chute)", font=FONT_BODY, weight=BOLD, color=THEME["danger"], font_size=20).next_to(ax, UP, buff=0.18)
        sida_badge = self.glass_card(
            VGroup(
                Text("Maladies opportunistes", font=FONT_BODY, weight=BOLD, color=THEME["warning"], font_size=19),
                Text("Phase SIDA déclarée", font=FONT_BODY, color=THEME["danger"], font_size=18),
            ).arrange(DOWN, buff=0.08),
            color=THEME["danger"], padding=0.16, width=3.8,
        ).next_to(ax, DOWN, buff=0.35)

        self.play(Create(ax), FadeIn(ax_title), run_time=1.3)
        self.play(Create(curve), run_time=2.2)
        self.play(FadeIn(sida_badge, scale=0.85), self.emphasize(sida_badge, times=0.8), run_time=1.8)
        self.wait(7.2)

        # Nettoyage (0.7 s)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.7)
