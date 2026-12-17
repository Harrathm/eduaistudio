# -*- coding: utf-8 -*-
"""
S07 — Régression linéaire : prédire un prix continu (Manim CE)
=============================================================
Source pédagogique : document p.14-15 (nuage surface/prix, droite de meilleure
adéquation, lecture d'un prix pour une surface nouvelle).

Contenu validé (ne rien inventer) :
  * 6 points du document : (92, 259 k€) (95, 237) (98, 272) (93, 234)
    (100, 252) (110, 300) ;
  * droite de meilleure adéquation + résidus verticaux fins ;
  * AUCUNE équation chiffrée à l'écran (ni pente, ni ordonnée à l'origine) :
    la pente est seulement NOMMÉE ;
  * annotations : « 100 m² → 252 000 € » (point observé) et
    « 105 m² → ≈ 288 000 € » (lecture sur la droite).

La droite est calée pour que la lecture à 105 m² donne bien 288 k€ (valeur
validée du document), tout en restant au plus près des moindres carrés.

Durée cible : 43.5 s (scene.json) — LTR (leçon fr), charte 2026.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "engines" / "manim"))

from manim import *  # noqa: F401,F403,E402
from eduai_style import THEME, EduaiScene, body_font, heading_font  # noqa: E402

# ------------------------------------------------------------------ données
X_MIN, X_MAX = 88.0, 114.0          # Surface (m²)
Y_MIN, Y_MAX = 220.0, 320.0         # Prix (k€)
X_TICKS = [90, 100, 110]
Y_TICKS = [220, 240, 260, 280, 300]

POINTS = [                          # (surface m², prix k€) — document
    (92.0, 259.0),
    (95.0, 237.0),
    (98.0, 272.0),
    (93.0, 234.0),
    (100.0, 252.0),
    (110.0, 300.0),
]
IDX_100 = 4                         # (100, 252) — exemple du document
SURF_100, PRIX_100 = 100.0, 252.0
SURF_NEW = 105.0

# Droite de meilleure adéquation (k€) : calée sur la lecture validée
# 105 m² -> 288 k€ ; aucune valeur n'est écrite à l'écran.
SLOPE = 3.686
INTER = -99.0


def line_y(x: float) -> float:
    return SLOPE * x + INTER


PRIX_NEW = line_y(SURF_NEW)         # 288.0 k€


class S07ProcessScene(EduaiScene):
    """Un nuage, une droite, une lecture : la sortie est un nombre."""

    def construct(self):
        ink = THEME["text"]
        soft = THEME["muted"]
        acc = THEME["primary"]

        # ------------------------------------------------------------ cadre
        title = self.title("Régression linéaire", font_size=40)
        kicker = Text(
            "prédire une valeur continue",
            font=body_font("prédire une valeur continue"),
            color=acc, font_size=22,
        ).next_to(title, DOWN, buff=0.10)

        axes = Axes(
            x_range=[X_MIN, X_MAX, 10], y_range=[Y_MIN, Y_MAX, 50],
            x_length=9.2, y_length=4.4, tips=False,
            axis_config={"color": soft, "stroke_width": 2.2},
        ).move_to([0.0, -0.45, 0.0])

        ticks = VGroup()
        labels = VGroup()
        for v in X_TICKS:
            p = axes.c2p(v, Y_MIN)
            ticks.add(Line(p + DOWN * 0.07, p, stroke_width=2, color=soft))
            lab = Text(str(v), font=body_font("0"), font_size=19, color=soft)
            lab.next_to(p, DOWN, buff=0.17)
            labels.add(lab)
        for v in Y_TICKS:
            p = axes.c2p(X_MIN, v)
            ticks.add(Line(p + LEFT * 0.07, p, stroke_width=2, color=soft))
            lab = Text(str(v), font=body_font("0"), font_size=19, color=soft)
            lab.next_to(p, LEFT, buff=0.17)
            labels.add(lab)

        x_name = Text("Surface (m²)", font=body_font("Surface (m²)"),
                      font_size=21, color=ink).move_to([-4.45, -3.34, 0])
        y_name = Text("Prix (k€)", font=body_font("Prix (k€)"),
                      font_size=21, color=ink).move_to([-4.55, 2.12, 0])

        # --------------------------------------------------------- le nuage
        dots = VGroup()
        for (x, y) in POINTS:
            d = Dot(axes.c2p(x, y), radius=0.095)
            d.set_fill(ink, opacity=1.0).set_stroke(THEME["raised"], width=1.6)
            dots.add(d)
        dots.set_z_index(4)
        dot_100 = dots[IDX_100]

        # ------------------------------------------- annotation 100 m²
        a1 = Text("100 m²", font=body_font("100 m²"), font_size=23, color=ink)
        a2 = Text("252 000 €", font=body_font("252 000 €"), font_size=23, color=acc)
        callout_100 = VGroup(a1, a2).arrange(DOWN, buff=0.06)
        callout_100.move_to([-0.20, -2.00, 0]).set_z_index(3)

        # ------------------------------------------- note de tendance
        trend = Text(
            "Plus la surface augmente, plus le prix monte",
            font=body_font("Plus la surface augmente, plus le prix monte"),
            font_size=22, color=soft,
        ).move_to([-0.55, 1.45, 0])

        # ------------------------------------------------ droite + résidus
        line_start = axes.c2p(89.0, line_y(89.0))
        line_end = axes.c2p(113.6, line_y(113.6))
        droite = Line(line_start, line_end, stroke_width=4.2,
                      color=acc).set_z_index(2)

        residuals = VGroup()
        for (x, y) in POINTS:
            seg = DashedLine(
                axes.c2p(x, y), axes.c2p(x, line_y(x)),
                dash_length=0.06, stroke_width=1.6, color=soft,
            ).set_z_index(1)
            residuals.add(seg)

        resid_tag = Text("résidus", font=body_font("résidus"), font_size=18,
                         color=soft).move_to([0.78, -0.72, 0])
        resid_leader = Line(
            resid_tag.get_left() + LEFT * 0.05,
            axes.c2p(100.4, 267.0),
            stroke_width=1.2, color=soft,
        ).set_opacity(0.7)

        # -------------------------------------------------- pente (nommée)
        slope_txt = Text(
            "pente = prix par m² supplémentaire",
            font=body_font("pente = prix par m² supplémentaire"),
            font_size=20, color=THEME["tertiary"],
        ).move_to([2.55, -1.55, 0])
        slope_leader = Line(
            slope_txt.get_top() + UP * 0.05,
            axes.c2p(106.9, 293.0),
            stroke_width=1.4, color=THEME["tertiary"],
        ).set_opacity(0.75)
        slope_group = VGroup(slope_txt, slope_leader)

        # ------------------------------------------------------ projection
        v_proj = DashedLine(
            axes.c2p(SURF_NEW, Y_MIN), axes.c2p(SURF_NEW, PRIX_NEW),
            dash_length=0.10, stroke_width=2.0, color=THEME["tertiary"],
        ).set_z_index(3)
        h_proj = DashedLine(
            axes.c2p(X_MIN, PRIX_NEW), axes.c2p(SURF_NEW, PRIX_NEW),
            dash_length=0.10, stroke_width=2.0, color=THEME["tertiary"],
        ).set_z_index(3)

        new_dot = Dot(axes.c2p(SURF_NEW, PRIX_NEW), radius=0.105)
        new_dot.set_fill(THEME["tertiary"], opacity=1.0).set_stroke(ink, width=2.0)
        new_dot.set_z_index(5)

        prix_txt = Text("≈ 288 000 €", font=heading_font("≈ 288 000 €"),
                        font_size=28, color=THEME["tertiary"], weight=BOLD)
        prix_txt.move_to([-2.95, 0.78, 0])

        surf_txt = Text("105 m²", font=body_font("105 m²"), font_size=21,
                        color=THEME["tertiary"])
        surf_txt.next_to(axes.c2p(SURF_NEW, Y_MIN), DOWN, buff=0.17)

        projection = VGroup(v_proj, h_proj, new_dot, prix_txt, surf_txt)

        # ---------------------------------------------------------- bilan
        closing = Text(
            "La sortie est un nombre, pas une classe",
            font=body_font("La sortie est un nombre, pas une classe"),
            font_size=24, color=ink,
        ).move_to([1.05, -3.34, 0])

        # ============================================================ RENDU
        self.play(Write(title), run_time=1.3)                     # 1.3
        self.play(FadeIn(kicker, shift=UP * 0.12), run_time=0.4)   # 1.7
        self.wait(0.4)                                            # 2.1

        self.play(Create(axes), run_time=1.8)                     # 3.9
        self.play(FadeIn(ticks), FadeIn(labels),
                  FadeIn(x_name), FadeIn(y_name), run_time=1.0)   # 4.9
        self.wait(0.7)                                            # 5.6

        self.play(
            LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.2),
            run_time=2.4,
        )                                                         # 8.0
        self.wait(0.5)                                            # 8.5

        self.play(FadeIn(callout_100, shift=UP * 0.10), run_time=1.1)  # 9.6
        self.wait(1.4)                                            # 11.0

        self.play(FadeIn(trend, shift=UP * 0.10), run_time=1.0)    # 12.0
        self.wait(1.6)                                            # 13.6
        self.play(FadeOut(trend), run_time=0.7)                    # 14.3

        # droite de meilleure adéquation
        self.play(Create(droite), run_time=2.2)                    # 16.5
        self.wait(0.5)                                            # 17.0
        self.play(
            LaggedStart(*[Create(s) for s in residuals], lag_ratio=0.18),
            run_time=2.4,
        )                                                         # 19.4
        self.wait(0.4)                                            # 19.8
        self.play(FadeIn(resid_tag), Create(resid_leader), run_time=0.8)  # 20.6
        # B4 (retiming voix) : « pente » est dit à 26,85 s — l'annotation
        # n'apparaît qu'à ~25,5 s et reste affichée jusqu'à ~30 s.
        self.wait(4.9)                                            # 25.5
        self.play(FadeIn(slope_group), run_time=1.2)              # 26.7
        self.wait(3.3)                                            # 30.0
        self.play(FadeOut(slope_group), run_time=0.8)             # 30.8

        # lecture pour une nouvelle maison — voix : « 105 » à 32,88 s,
        # « 288 » à 35,37 s : la projection arrive sur ces phrases.
        self.wait(0.8)                                            # 31.6
        self.play(Create(v_proj), run_time=1.2)                   # 32.8
        self.play(Create(h_proj), run_time=1.2)                   # 34.0
        self.play(FadeIn(prix_txt, shift=UP * 0.10), run_time=1.0)  # 35.0
        self.wait(0.5)                                            # 35.5 pause charte
        self.play(FadeIn(surf_txt, shift=DOWN * 0.08),
                  FadeIn(new_dot, scale=0.6), run_time=0.7)       # 36.2
        self.play(self.emphasize(prix_txt, times=1.2))            # 37.4

        self.play(FadeIn(closing, shift=UP * 0.12), run_time=1.0)  # 38.4
        self.wait(0.4)                                            # 38.8
        self.play(
            ShowPassingFlash(
                droite.copy().set_stroke(THEME["tertiary"], width=9),
                time_width=0.45,
            ),
            run_time=1.4,
        )                                                         # 40.2
        self.wait(0.8)                                            # 41.0
        self.play(self.emphasize(VGroup(h_proj, prix_txt), times=1.0))  # 42.0
        self.wait(0.5)                                            # 42.5
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.0)   # 43.5
