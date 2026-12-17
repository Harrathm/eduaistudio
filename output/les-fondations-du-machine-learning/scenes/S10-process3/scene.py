# -*- coding: utf-8 -*-
"""
S10 — Boucle agent-environnement (RL) (Manim CE)
=================================================
Source pédagogique : p.18 (boucle à cinq éléments du renforcement).

Contenu validé (ne rien inventer) :
  * cycle fermé Agent -> Action -> Environnement -> État -> Agent,
    flèches tracées une à une (Create, ease-out-expo via EduaiScene.play) ;
  * nœuds : Agent à gauche (orange charte), Action en haut,
    Environnement à droite (surface #1A2E4A), État en bas ;
  * au centre, une petite grille de labyrinthe avec un pion : l'état ;
  * l'environnement renvoie une flèche orange pointillée vers l'Agent,
    badge « Récompense +1 / −1 » (+1 en vert, −1 en rouge, clignotés
    une seule fois), pause de 0,5 s sur le badge ;
  * aucun compteur, aucune formule à l'écran.
Texte écran : « Agent → Action → Environnement → État | Récompense +1 / −1 »

Durée cible : 41,5 s (scene.json) — LTR (leçon fr), charte 2026 navy/orange.
Le +1 vert / −1 rouge du badge validé sont les deux seuls hors-palette,
rendus par les constantes nommées GREEN / RED de Manim (aucun hexadécimal
codé en dur, conformément à eduai_style).
"""
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "engines" / "manim"))

from manim import *  # noqa: F401,F403,E402
from eduai_style import THEME, EduaiScene, body_font, heading_font  # noqa: E402

# ------------------------------------------------------------ positions
AGENT_C = np.array([-4.55, 0.25, 0.0])
ACTION_C = np.array([0.0, 1.85, 0.0])
ENV_C = np.array([4.55, 0.25, 0.0])
ETAT_C = np.array([0.0, -1.95, 0.0])
MAZE_C = np.array([0.0, -0.10, 0.0])


class S10ProcessScene(EduaiScene):
    """Boucle agent-environnement : quatre nœuds, un cycle, un retour."""

    def construct(self):
        ink = THEME["text"]
        soft = THEME["muted"]

        # ------------------------------------------------------------ cadre
        title = self.title("Boucle agent-environnement (RL)", font_size=38)
        kicker = Text(
            "cinq éléments, une boucle fermée",
            font=body_font("cinq éléments, une boucle fermée"),
            color=THEME["primary"], font_size=21,
        ).next_to(title, DOWN, buff=0.10)

        # ------------------------------------------------------------- nœuds
        def node(label, center, width, fill, stroke, txt_color):
            card = RoundedRectangle(
                corner_radius=0.18, width=width, height=1.05,
                stroke_color=stroke, stroke_width=2.4,
                fill_color=fill, fill_opacity=1.0,
            ).move_to(center)
            word = Text(
                label, font=body_font(label), weight=BOLD,
                font_size=27, color=txt_color,
            ).move_to(center)
            return VGroup(card, word).set_z_index(2)

        agent = node("Agent", AGENT_C, 2.5, THEME["primary"],
                     THEME["tertiary"], THEME["bg"])
        action = node("Action", ACTION_C, 2.5, THEME["surface"],
                      THEME["tertiary"], ink)
        env = node("Environnement", ENV_C, 3.1, THEME["surface"],
                   THEME["primary"], ink)
        etat = node("État", ETAT_C, 2.3, THEME["surface"],
                    THEME["tertiary"], ink)

        # ------------------------------------------- labyrinthe (l'état)
        cell = 0.46
        mx0, mx1 = MAZE_C[0] - 2 * cell, MAZE_C[0] + 2 * cell     # -0.92..0.92
        my0, my1 = MAZE_C[1] - 1.5 * cell, MAZE_C[1] + 1.5 * cell  # -0.79..0.59

        maze_panel = RoundedRectangle(
            corner_radius=0.16, width=2.30, height=1.95,
            stroke_color=THEME["raised"], stroke_width=2.2,
            fill_color=THEME["surface"], fill_opacity=1.0,
        ).move_to(MAZE_C).set_z_index(0)

        grid = VGroup()
        for gx in (-0.92, -0.46, 0.0, 0.46, 0.92):
            grid.add(Line(
                [MAZE_C[0] + gx, my0, 0], [MAZE_C[0] + gx, my1, 0],
                stroke_width=1.4, color=soft,
            ).set_opacity(0.45))
        for gy in (-0.69, -0.23, 0.23, 0.69):
            grid.add(Line(
                [mx0, MAZE_C[1] + gy, 0], [mx1, MAZE_C[1] + gy, 0],
                stroke_width=1.4, color=soft,
            ).set_opacity(0.45))
        grid.set_z_index(1)

        walls = VGroup(
            Line([0.46, my0, 0], [0.46, -0.33, 0],
                 stroke_width=3.5, color=THEME["tertiary"]),
            Line([0.0, 0.13, 0], [0.92, 0.13, 0],
                 stroke_width=3.5, color=THEME["tertiary"]),
            Line([-0.46, 0.13, 0], [-0.46, my1, 0],
                 stroke_width=3.5, color=THEME["tertiary"]),
        ).set_z_index(2)

        goal = Square(
            side_length=0.22, stroke_width=1.5,
            stroke_color=ink, fill_color=THEME["tertiary"], fill_opacity=1.0,
        ).move_to([0.69, 0.36, 0]).set_z_index(3)

        pawn = Dot([0.23, -0.10, 0], radius=0.13)
        pawn.set_fill(THEME["primary"], opacity=1.0).set_stroke(ink, width=2.5)
        pawn.set_z_index(3)

        maze_group = VGroup(maze_panel, grid, walls, goal, pawn)

        # ------------------------------------------- flèches du cycle fermé
        arrow_agent_action = self.flow_arrow(
            [-3.20, 0.75, 0], [-1.15, 1.55, 0], color=THEME["primary"],
        )
        arrow_action_env = self.flow_arrow(
            [1.15, 1.55, 0], [2.90, 0.75, 0], color=THEME["primary"],
        )
        arrow_env_etat = self.flow_arrow(
            [3.20, -0.15, 0], [1.05, -1.65, 0], color=THEME["primary"],
        )
        arrow_etat_agent = self.flow_arrow(
            [-1.05, -1.65, 0], [-3.30, -0.05, 0], color=THEME["primary"],
        )

        # ------------------------------- retour pointillé de l'environnement
        # passe sous le nœud État (aucun croisement avec le labyrinthe)
        reward_path = VMobject()
        reward_path.set_points_smoothly([
            np.array([4.45, -0.40, 0.0]),
            np.array([4.45, -2.20, 0.0]),
            np.array([4.10, -3.02, 0.0]),
            np.array([2.00, -3.12, 0.0]),
            np.array([0.00, -3.14, 0.0]),
            np.array([-2.00, -3.12, 0.0]),
            np.array([-4.10, -3.02, 0.0]),
            np.array([-4.45, -2.20, 0.0]),
            np.array([-4.45, -0.55, 0.0]),
        ])
        reward_curve = DashedVMobject(
            reward_path, num_dashes=30, dashed_ratio=0.55,
        ).set_color(THEME["primary"]).set_stroke(width=4.5).set_z_index(1)

        reward_tip = Triangle(
            stroke_width=0, fill_color=THEME["primary"], fill_opacity=1.0,
        ).scale(0.16).move_to([-4.45, -0.42, 0]).set_z_index(2)

        # ------------------------------------------------------------- badge
        reward_word = Text(
            "Récompense", font=heading_font("Récompense"), weight=BOLD,
            font_size=23, color=ink,
        )
        plus_txt = Text(
            "+1", font=body_font("+1"), weight=BOLD,
            font_size=26, color=GREEN,
        )
        sep_txt = Text(
            "/", font=body_font("/"), font_size=24, color=soft,
        )
        minus_txt = Text(
            "−1", font=body_font("−1"), weight=BOLD,
            font_size=26, color=RED,
        )
        score_row = VGroup(plus_txt, sep_txt, minus_txt).arrange(RIGHT, buff=0.14)
        badge_content = VGroup(reward_word, score_row).arrange(DOWN, buff=0.06)
        badge = self.panel_card(
            badge_content, color=THEME["primary"], padding=0.12,
        ).move_to([0.0, -3.18, 0]).set_z_index(4)

        # ============================================================ RENDU
        self.play(Write(title), run_time=1.3)                     # 1.3
        self.play(FadeIn(kicker, shift=UP * 0.12), run_time=0.4)   # 1.7
        self.wait(0.5)                                            # 2.2

        # les quatre nœuds, en LaggedStart dans l'ordre du cycle
        self.play(
            LaggedStart(
                *[FadeIn(n, scale=0.85, shift=UP * 0.08)
                  for n in (agent, action, env, etat)],
                lag_ratio=0.25,
            ),
            run_time=2.0,
        )                                                         # 4.2
        self.wait(1.0)                                            # 5.2

        # l'état illustré au centre : le labyrinthe et son pion
        self.play(FadeIn(maze_group, scale=0.92), run_time=1.2)    # 6.4
        self.play(self.emphasize(pawn, times=0.9))                # 7.3
        self.wait(1.7)                                            # 9.0

        # le cycle fermé, flèche par flèche (Create, ease-out-expo)
        self.play(Create(arrow_agent_action), run_time=1.4)       # 10.4
        self.wait(0.9)                                            # 11.3
        self.play(Create(arrow_action_env), run_time=1.4)         # 12.7
        self.wait(0.9)                                            # 13.6
        self.play(Create(arrow_env_etat), run_time=1.4)           # 15.0
        self.wait(0.9)                                            # 15.9
        self.play(Create(arrow_etat_agent), run_time=1.4)         # 17.3
        self.wait(0.8)                                            # 18.1
        self.play(self.emphasize(agent, times=0.9))               # 19.0
        self.wait(1.6)                                            # 20.6

        # l'environnement renvoie la récompense (pointillés orange)
        self.play(Create(reward_curve), run_time=1.5)             # 22.1
        self.play(FadeIn(reward_tip, scale=0.6), run_time=0.3)    # 22.4
        self.wait(0.6)                                            # 23.0

        # badge Récompense : pause 0,5 s, puis +1 et −1 clignotés une fois
        self.play(FadeIn(badge, scale=0.9), run_time=0.9)         # 23.9
        self.wait(0.5)                                            # 24.4
        self.play(self.emphasize(plus_txt, times=0.8))            # 25.2
        self.wait(0.5)                                            # 25.7
        self.play(self.emphasize(minus_txt, times=0.8))           # 26.5
        self.wait(1.9)                                            # 28.4

        # reprise de la boucle, dans l'ordre du commentaire (essais-erreurs)
        self.play(self.emphasize(agent, times=1.0))               # 29.4
        self.wait(1.3)                                            # 30.7
        self.play(self.emphasize(env, times=1.0))                 # 31.7
        self.wait(1.3)                                            # 33.0
        self.play(self.emphasize(etat, times=1.0))                # 34.0
        self.wait(1.0)                                            # 35.0
        self.play(self.emphasize(action, times=1.0))              # 36.0
        self.wait(1.6)                                            # 37.6
        self.play(self.emphasize(maze_group, times=1.0))          # 38.6
        self.wait(1.5)                                            # 40.1

        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.9)  # 41.0
