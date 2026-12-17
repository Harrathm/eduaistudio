# -*- coding: utf-8 -*-
"""
S03 — Les deux divisions de la méiose (Manim CE, 13.0 s, fr)
Séquence : cellule mère 2n -> Méiose I -> 2 cellules -> Méiose II -> 4 cellules n.
Sans réplication d'ADN entre les deux divisions.
"""
import os
import sys

import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "engines" / "manim"))

from manim import *  # noqa: F403
from eduai_style import EduaiScene, THEME, FONT_BODY_LATIN  # noqa: E402


def _cell(label, ploidy, radius=0.78, color=None):
    color = color or THEME["genetics"]
    circle = Circle(radius=radius, stroke_color=color, stroke_width=3.5,
                    fill_color=THEME["raised"], fill_opacity=0.9)
    lab = Text(label, font=FONT_BODY_LATIN, weight=BOLD,
               color=THEME["text"], font_size=22 if radius < 0.7 else 26)
    plo = Text(ploidy, font=FONT_BODY_LATIN, weight=BOLD,
               color=color, font_size=24 if radius < 0.7 else 30)
    lab.next_to(circle.get_center(), UP, buff=0.16)
    plo.next_to(circle.get_center(), DOWN, buff=0.14)
    return VGroup(circle, lab, plo)


class S03ProcessScene(EduaiScene):
    """Les deux divisions de la méiose — domaine genetics."""

    def construct(self):
        self.camera.background_color = THEME["bg"]

        title = self.title("Méiose I et II : deux divisions", color=THEME["genetics"])
        self.play(Write(title), run_time=1.0)

        # Cellule mère diploïde (gauche)
        mother = _cell("Cellule mère", "2n")
        mother.move_to(LEFT * 4.6 + DOWN * 0.7)
        self.play(FadeIn(mother, scale=0.7), run_time=1.0)

        # --- Méiose I : séparation des paires homologues ---
        mid1 = _cell("Cellule fille", "n", radius=0.66)
        mid1.move_to(UP * 0.75 + DOWN * 0.2)
        mid2 = _cell("Cellule fille", "n", radius=0.66)
        mid2.move_to(DOWN * 1.85)

        arrow1a = self.flow_arrow(mother.get_right() + RIGHT * 0.1, mid1.get_left() + LEFT * 0.1)
        arrow1b = self.flow_arrow(mother.get_right() + RIGHT * 0.1, mid2.get_left() + LEFT * 0.1)
        label1 = Text("Méiose I\npaires homologues séparées", font=FONT_BODY_LATIN,
                     color=THEME["primary"], font_size=28, line_spacing=0.9)
        label1.scale(0.85).move_to(LEFT * 3.3 + UP * 2.0)

        self.play(Create(arrow1a), Create(arrow1b), run_time=1.2)
        self.play(FadeIn(label1, shift=UP * 0.2), run_time=0.8)
        self.play(FadeIn(mid1, scale=0.7), FadeIn(mid2, scale=0.7), run_time=1.2)

        # --- Méiose II : séparation des chromatides sœurs ---
        finals = VGroup()
        positions = [UP * 1.55, UP * 0.3, DOWN * 0.95, DOWN * 2.2]
        finals_list = []
        for pos in positions:
            c = _cell("Gamète", "n", radius=0.55)
            c.move_to(pos + RIGHT * 4.5)
            finals_list.append(c)
            finals.add(c)

        arrow2a = self.flow_arrow(mid1.get_right() + RIGHT * 0.1, finals_list[0].get_left() + LEFT * 0.1)
        arrow2b = self.flow_arrow(mid1.get_right() + RIGHT * 0.1, finals_list[1].get_left() + LEFT * 0.1)
        arrow2c = self.flow_arrow(mid2.get_right() + RIGHT * 0.1, finals_list[2].get_left() + LEFT * 0.1)
        arrow2d = self.flow_arrow(mid2.get_right() + RIGHT * 0.1, finals_list[3].get_left() + LEFT * 0.1)
        label2 = Text("Méiose II\nchromatides sœurs séparées", font=FONT_BODY_LATIN,
                     color=THEME["secondary"], font_size=28, line_spacing=0.9)
        label2.scale(0.85).move_to(RIGHT * 3.4 + UP * 2.45)

        self.play(Create(arrow2a), Create(arrow2b), Create(arrow2c), Create(arrow2d), run_time=1.2)
        self.play(FadeIn(label2, shift=UP * 0.2), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(c, scale=0.7) for c in finals_list], lag_ratio=0.3), run_time=1.6)
        self.play(self.emphasize(finals, times=1.1))

        # Note : pas de réplication d'ADN entre I et II — 4 cellules haploïdes
        note = Text("Sans réplication d'ADN entre I et II : 4 cellules haploïdes (n)",
                   font=FONT_BODY_LATIN, color=THEME["warning"], font_size=30)
        note.scale(0.85).to_edge(DOWN, buff=0.55)
        self.play(FadeIn(note, shift=UP * 0.25), run_time=1.0)

        self.wait(2.0)
