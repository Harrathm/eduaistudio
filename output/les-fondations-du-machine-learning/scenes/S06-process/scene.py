# -*- coding: utf-8 -*-
"""
S06 — Classification supervisée : la droite séparatrice (Manim CE)
=================================================================
Source pédagogique : p.13-14 (frontière de décision = droite séparatrice).

Contenu validé (ne rien inventer) :
  * axes « Taille » (x) et « Poids » (y) — features de l'animal ;
  * chats (classe 1) : (92, 133), (87, 135) ;
  * chiens (classe 2) : (105, 170), (103, 155), (107, 150) ;
  * frontière = UNE DROITE (x + y = 240) — aucune courbe, aucune sigmoïde ;
  * nouvel animal (105, 140) -> côté chien -> « Prédiction : Chien ».

Durée cible : 41.0 s (scene.json) — LTR (leçon fr), charte 2026 (navy/orange).
Les deux « couleurs de classe » restent dans la palette : chats = raised (bleu
kohli de la charte) cerclés de blanc, chiens = primary (orange 100 %).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "engines" / "manim"))

from manim import *  # noqa: F401,F403,E402
from eduai_style import THEME, EduaiScene, body_font, heading_font  # noqa: E402

# ------------------------------------------------------------------ données
X_MIN, X_MAX = 80.0, 120.0          # Taille
Y_MIN, Y_MAX = 125.0, 175.0         # Poids
X_TICKS = [80, 90, 100, 110, 120]
Y_TICKS = [130, 150, 170]

CHATS = [(92.0, 133.0), (87.0, 135.0)]
CHIENS = [(105.0, 170.0), (103.0, 155.0), (107.0, 150.0)]
NOUVEAU = (105.0, 140.0)

# frontière : x + y = 240  (droite séparatrice validée)
FRONTIERE_C = 240.0


def _front_y(x: float) -> float:
    return FRONTIERE_C - x


class S06ProcessScene(EduaiScene):
    """Classification supervisée : deux nuages, une droite, une prédiction."""

    def construct(self):
        # Les deux classes restent dans la palette : le bleu des chats est un
        # éclaircissement du kohli « raised » (mélange de deux couleurs THÉME),
        # les chiens gardent l'orange 100 % de la charte.
        chat_fill = interpolate_color(
            ManimColor(THEME["raised"]), ManimColor(THEME["text"]), 0.45,
        )
        dog_fill = THEME["primary"]
        ink = THEME["text"]
        soft = THEME["muted"]

        # ------------------------------------------------------------ cadre
        title = self.title("Classification supervisée", font_size=40)
        kicker = Text(
            "la droite séparatrice",
            font=body_font("la droite séparatrice"),
            color=THEME["primary"], font_size=22,
        ).next_to(title, DOWN, buff=0.10)

        axes = Axes(
            x_range=[X_MIN, X_MAX, 10], y_range=[Y_MIN, Y_MAX, 10],
            x_length=9.4, y_length=4.5, tips=False,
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

        x_name = Text("Taille", font=body_font("Taille"), font_size=22,
                      color=ink).move_to([-4.30, -3.30, 0])
        y_name = Text("Poids", font=body_font("Poids"), font_size=22,
                      color=ink).move_to([-4.65, 2.12, 0])

        # --------------------------------------------------------- légende
        def legend_row(fill, stroke, txt):
            dot = Dot(radius=0.085).set_fill(fill, opacity=1.0)
            dot.set_stroke(stroke, width=2.0)
            word = Text(txt, font=body_font(txt), font_size=22, color=ink)
            return VGroup(dot, word).arrange(RIGHT, buff=0.16)

        legend = VGroup(
            legend_row(chat_fill, ink, "chats"),
            legend_row(dog_fill, THEME["tertiary"], "chiens"),
        ).arrange(RIGHT, buff=0.55).move_to([-2.35, 1.42, 0])

        # ------------------------------------------------------ nuage chats
        chat_dots = VGroup()
        for (x, y) in CHATS:
            d = Dot(axes.c2p(x, y), radius=0.105)
            d.set_fill(chat_fill, opacity=1.0).set_stroke(ink, width=2.2)
            chat_dots.add(d)
        chat_dots.set_z_index(3)

        dog_dots = VGroup()
        for (x, y) in CHIENS:
            d = Dot(axes.c2p(x, y), radius=0.105)
            d.set_fill(dog_fill, opacity=1.0).set_stroke(THEME["tertiary"], width=1.8)
            dog_dots.add(d)
        dog_dots.set_z_index(3)

        # --------------------------------------------- frontière + régions
        x_left = X_MIN
        y_left = _front_y(x_left)                     # 160
        x_bottom = FRONTIERE_C - Y_MIN                # 115
        p_a = axes.c2p(x_left, y_left)
        p_b = axes.c2p(x_bottom, Y_MIN)

        region_chats = Polygon(
            axes.c2p(X_MIN, Y_MIN), p_a, p_b,
            stroke_width=0, fill_color=THEME["raised"], fill_opacity=0.55,
        ).set_z_index(0)

        region_chiens = Polygon(
            p_a, axes.c2p(X_MIN, Y_MAX), axes.c2p(X_MAX, Y_MAX),
            axes.c2p(X_MAX, Y_MIN), p_b,
            stroke_width=0, fill_color=dog_fill, fill_opacity=0.18,
        ).set_z_index(0)

        frontiere = Line(p_a, p_b, stroke_width=4.2,
                         color=THEME["tertiary"]).set_z_index(2)

        front_label = Text(
            "Frontière de décision",
            font=body_font("Frontière de décision"),
            color=THEME["tertiary"], font_size=23,
        ).move_to([-3.25, 0.80, 0])
        front_leader = Line(
            front_label.get_bottom() + DOWN * 0.04,
            axes.c2p(87.2, _front_y(87.2)) + UP * 0.10,
            stroke_width=1.6, color=THEME["tertiary"],
        ).set_opacity(0.8).set_z_index(2)
        front_group = VGroup(front_label, front_leader)

        # -------------------------------------------------- nouvel animal
        new_dot = Dot(axes.c2p(*NOUVEAU), radius=0.135)
        new_dot.set_fill(ink, opacity=1.0).set_stroke(THEME["primary"], width=3.5)
        new_dot.set_z_index(5)

        v_guide = DashedLine(
            axes.c2p(NOUVEAU[0], Y_MIN), axes.c2p(*NOUVEAU),
            dash_length=0.10, stroke_width=1.8, color=THEME["tertiary"],
        ).set_opacity(0.55).set_z_index(1)
        h_guide = DashedLine(
            axes.c2p(X_MIN, NOUVEAU[1]), axes.c2p(*NOUVEAU),
            dash_length=0.10, stroke_width=1.8, color=THEME["tertiary"],
        ).set_opacity(0.55).set_z_index(1)

        x_readout = Text("105", font=body_font("0"), font_size=21,
                         color=THEME["tertiary"])
        x_readout.next_to(axes.c2p(105, Y_MIN), DOWN, buff=0.17)
        y_readout = Text("140", font=body_font("0"), font_size=21,
                         color=THEME["tertiary"])
        y_readout.next_to(axes.c2p(X_MIN, 140), LEFT, buff=0.17)

        coord_label = Text(
            "(105, 140)", font=body_font("0"), font_size=22, color=ink,
        ).move_to([-1.55, -1.42, 0])
        coord_leader = Line(
            coord_label.get_right() + RIGHT * 0.06,
            new_dot.get_left() + LEFT * 0.10,
            stroke_width=1.4, color=THEME["tertiary"],
        ).set_opacity(0.7)

        # ------------------------------------------------------ prédiction
        pred_head = Text("Prédiction :", font=body_font("Prédiction :"),
                         font_size=24, color=ink)
        pred_value = Text("Chien", font=heading_font("Chien"),
                          font_size=30, color=THEME["primary"], weight=BOLD)
        pred_content = VGroup(pred_head, pred_value).arrange(RIGHT, buff=0.14)
        pred_card = self.panel_card(pred_content, color=THEME["primary"]).set_z_index(4)
        pred_card.move_to([3.45, -1.52, 0])
        pred_leader = Line(
            pred_card.get_left() + LEFT * 0.04, new_dot.get_right() + RIGHT * 0.12,
            stroke_width=1.6, color=THEME["primary"],
        ).set_z_index(4)

        # --------------------------------------------------------- légendes
        caption = Text(
            "Une droite sépare chats et chiens",
            font=body_font("Une droite sépare chats et chiens"),
            font_size=24, color=ink,
        ).move_to([-0.55, -3.32, 0])

        note_apprise = Text(
            "frontière apprise", font=body_font("frontière apprise"),
            font_size=17, color=soft,
        ).move_to([4.55, -3.31, 0])

        # ============================================================ RENDU
        self.play(Write(title), run_time=1.3)
        self.play(FadeIn(kicker, shift=UP * 0.12), run_time=0.4)
        self.wait(0.4)                                          # 1.7

        self.play(Create(axes), run_time=1.8)                    # 3.5
        self.play(
            FadeIn(ticks), FadeIn(labels),
            FadeIn(x_name), FadeIn(y_name), run_time=1.0,
        )                                                        # 4.5
        self.wait(0.6)

        self.play(FadeIn(legend), run_time=0.9)                  # 6.0
        self.play(
            LaggedStart(*[GrowFromCenter(d) for d in chat_dots], lag_ratio=0.3),
            run_time=1.6,
        )                                                        # 7.6
        self.play(
            LaggedStart(*[GrowFromCenter(d) for d in dog_dots], lag_ratio=0.25),
            run_time=1.8,
        )                                                        # 9.4
        self.wait(0.8)

        # frontière : une droite, tracée une seule fois (pas de rebond)
        self.play(Create(frontiere), run_time=2.0)                # 12.2
        self.wait(0.5)                                            # 12.7 pause charte
        self.play(
            FadeIn(region_chats), FadeIn(region_chiens), run_time=1.4,
        )                                                        # 14.1
        self.play(FadeIn(front_group), run_time=1.0)              # 15.1
        self.wait(1.4)

        # nouvel animal
        self.play(FadeIn(new_dot, scale=0.55), run_time=0.9)      # 17.4
        self.play(self.emphasize(new_dot, times=0.9))             # 18.3
        self.play(Create(v_guide), run_time=0.9)                  # 19.2
        self.play(Create(h_guide), run_time=0.9)                  # 20.1
        self.play(FadeIn(x_readout, shift=DOWN * 0.08),
                  FadeIn(y_readout, shift=LEFT * 0.08), run_time=0.7)   # 20.8
        self.play(FadeIn(coord_label), Create(coord_leader), run_time=0.7)  # 21.5
        self.wait(1.1)

        self.play(FadeIn(pred_card, scale=0.9), Create(pred_leader),
                  run_time=1.0)                                  # 23.6
        self.wait(0.7)
        self.play(FadeIn(caption, shift=UP * 0.12), run_time=0.9)  # 25.2
        self.wait(2.1)

        # la frontière est « apprise » : on la nomme sous l'axe
        self.play(FadeIn(note_apprise), run_time=0.9)             # 28.2
        self.wait(2.0)

        # proximité des chiens ...
        self.play(Indicate(dog_dots, color=THEME["tertiary"], scale_factor=1.06),
                  run_time=1.2)                                  # 31.4
        self.wait(0.6)
        # ... mais c'est la frontière qui décide (balayage, la droite garde sa couleur)
        self.play(
            ShowPassingFlash(
                frontiere.copy().set_stroke(THEME["primary"], width=9),
                time_width=0.45,
            ),
            run_time=1.3,
        )                                                         # 33.3
        self.wait(3.0)
        self.play(Indicate(new_dot, color=THEME["tertiary"], scale_factor=1.1),
                  run_time=1.1)                                  # 37.4
        self.wait(2.3)

        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.9)  # 41.0
