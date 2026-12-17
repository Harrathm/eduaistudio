# -*- coding: utf-8 -*-
"""
S06 — Arc réflexe myotatique (Manim CE) — version française (fr), sens du message LTR.
=====================================================================================
Chaîne représentée de GAUCHE à DROITE (premier élément à gauche) :
  étirement du muscle -> potentiel de récepteur -> neurone sensitif Ia (ganglion de la
  racine dorsale) -> moelle épinière (synapse DIRECTE dans la corne ventrale) ->
  motoneurone -> jonction neuromusculaire -> contraction du même muscle.

DÉTERMINANT SCIENTIFIQUE (F01) : le réflexe myotatique est MONOSYNAPTIQUE.
Le neurone sensitif Ia fait synapse directement sur le motoneurone, SANS interneurone.
Le corps cellulaire du motoneurone siège dans la CORNE VENTRALE (le message sensitif
y descend depuis la racine dorsale) ; tout le trajet reste SPINAL (pas de cerveau).

Contraintes studio : héritage EduaiScene, couleurs de THEME uniquement,
Cairo (titres) / Tajawal (textes) — les deux portent le latin ; durée cible 44.5 s.

Note technique : les glyphes U+2192 (flèche) et U+03B1 (alpha) sont ABSENTS de
Cairo/Tajawal sur cette machine (vérifié par rendu) — d'où les vraies flèches Manim
dans le sous-titre et l'abandon du glyphe grec "alpha".
"""
from pathlib import Path
import sys

# engines/manim (racine du projet = parents[4] depuis ce fichier)
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "engines" / "manim"))

from manim import *  # noqa: E402,F403
from eduai_style import EduaiScene, THEME, FONT_HEADING, FONT_BODY  # noqa: E402

# --------------------------------------------------------------- palette (THEME)
ANAT = THEME["anatomy"]     # structures musculaires
BIO = THEME["biology"]      # fuseau + voie sensitive
PRIM = THEME["primary"]     # système nerveux central / marque EDUAI
SEC = THEME["secondary"]    # réponse / contraction
WARN = THEME["warning"]     # influx nerveux + synapse
TXT = THEME["text"]
MUTED = THEME["muted"]
SURF = THEME["surface"]
TERT = THEME["tertiary"]

ROW_Y = -0.10               # ligne des icônes
TITLE_Y = 1.45              # titres d'étape (ligne commune)
CAP_Y = -1.85               # légendes d'étape (ligne commune)
SPAN = 12.4                 # largeur utile de la rangée
ICON_SCALE = 0.92           # réduction homothétique des cinq icônes


class S06ProcessScene(EduaiScene):
    """S06 — Arc réflexe myotatique : monosynaptique, spinal, trajet de gauche à droite."""

    # ---------------------------------------------------------------- utilitaires
    @staticmethod
    def _head(txt, color, size=19):
        return Text(txt, font=FONT_HEADING, weight=BOLD, color=color, font_size=size)

    @staticmethod
    def _body(txt, color=None, size=15):
        return Text(txt, font=FONT_BODY, color=color or MUTED, font_size=size)

    def _mini_arrow(self):
        """Petite flèche de texte (le glyphe U+2192 manque dans les deux fontes)."""
        return Arrow(LEFT * 0.30, RIGHT * 0.30, buff=0, stroke_width=3.0,
                     color=MUTED, max_tip_length_to_length_ratio=0.40)

    def _link(self, src, dst, color, sw=4.5, gap=0.14):
        """Connecteur horizontal entre deux étapes, à la hauteur de la rangée."""
        return self.flow_arrow(np.array([src.get_right()[0] + gap, ROW_Y, 0.0]),
                               np.array([dst.get_left()[0] - gap, ROW_Y, 0.0]),
                               color=color, stroke_width=sw)

    # ---------------------------------------------------------------- icônes
    def _icon_stretch(self):
        """1. Muscle étiré : marteau sur le tendon, fuseau (récepteur) dans le ventre."""
        body = RoundedRectangle(corner_radius=0.30, width=1.58, height=0.76,
                                stroke_color=ANAT, stroke_width=2.6,
                                fill_color=ANAT, fill_opacity=0.14)
        fibres = VGroup(*[Line(LEFT * 0.60 + UP * y, RIGHT * 0.60 + UP * y,
                               color=ANAT, stroke_width=1.2)
                          for y in (-0.21, 0.0, 0.21)])
        lens = Ellipse(width=0.80, height=0.38, stroke_color=BIO, stroke_width=2.4,
                       fill_color=SURF, fill_opacity=0.96)
        core = VGroup(*[Line(LEFT * 0.27 + UP * y, RIGHT * 0.27 + UP * y,
                             color=BIO, stroke_width=1.2) for y in (-0.09, 0.0, 0.09)])
        spindle = VGroup(lens, core)
        tendon = RoundedRectangle(corner_radius=0.04, width=0.30, height=0.18,
                                  stroke_color=ANAT, stroke_width=1.4,
                                  fill_color=ANAT, fill_opacity=0.95)
        tendon.next_to(body, RIGHT, buff=0.02)
        muscle = VGroup(body, fibres, spindle, tendon)

        pivot = tendon.get_right() + np.array([0.45, 0.78, 0.0])
        handle = Line(pivot, pivot + np.array([-0.50, -0.38, 0.0]),
                      color=TERT, stroke_width=6)
        head = RoundedRectangle(corner_radius=0.05, width=0.36, height=0.26,
                                stroke_color=TERT, stroke_width=1.4,
                                fill_color=TERT, fill_opacity=0.92)
        head.move_to(pivot + np.array([-0.55, -0.40, 0.0])).rotate(0.68)
        hammer = VGroup(handle, head)
        return VGroup(muscle, hammer), muscle, tendon, hammer

    def _icon_receptor(self):
        """2. Fuseau neuromusculaire + potentiel de récepteur (potentiel gradué)."""
        lens = Ellipse(width=1.40, height=0.58, stroke_color=BIO, stroke_width=2.4,
                       fill_color=SURF, fill_opacity=0.96).shift(DOWN * 0.40)
        core = VGroup(*[Line(LEFT * 0.50 + DOWN * 0.40 + UP * y,
                             RIGHT * 0.50 + DOWN * 0.40 + UP * y,
                             color=BIO, stroke_width=1.2) for y in (-0.13, 0.0, 0.13)])
        trace = VMobject(stroke_color=WARN, stroke_width=3.4)
        trace.set_points_smoothly([
            LEFT * 0.78 + UP * 0.26, LEFT * 0.42 + UP * 0.30,
            LEFT * 0.18 + UP * 0.46, UP * 0.88,
            RIGHT * 0.18 + UP * 0.46, RIGHT * 0.42 + UP * 0.30,
            RIGHT * 0.78 + UP * 0.26,
        ])
        return VGroup(lens, core, trace), lens, trace

    def _icon_cord(self):
        """3. Coupe de moelle : corne dorsale / corne ventrale + synapse DIRECTE."""
        cord = RoundedRectangle(corner_radius=0.36, width=2.15, height=2.35,
                                stroke_color=PRIM, stroke_width=2.8,
                                fill_color=SURF, fill_opacity=0.96)
        gm_link = Rectangle(width=0.20, height=0.95, stroke_width=0,
                            fill_color=MUTED, fill_opacity=0.22).move_to(DOWN * 0.01)
        gm_dors = Circle(radius=0.22, stroke_color=MUTED, stroke_width=1.3,
                         fill_color=MUTED, fill_opacity=0.30).move_to(UP * 0.62 + RIGHT * 0.02)
        gm_vent = Circle(radius=0.26, stroke_color=MUTED, stroke_width=1.3,
                         fill_color=MUTED, fill_opacity=0.30).move_to(DOWN * 0.58 + RIGHT * 0.10)
        grey = VGroup(gm_link, gm_dors, gm_vent)
        horns = VGroup(
            self._body("dorsale", MUTED, 13).move_to(LEFT * 0.50 + UP * 0.99),
            self._body("ventrale", MUTED, 13).move_to(LEFT * 0.50 + DOWN * 0.99),
        )
        shell = VGroup(cord, grey, horns)

        # fibre sensitive Ia : entre par la racine dorsale, descend vers la corne ventrale
        ia = VMobject(stroke_color=BIO, stroke_width=3.0)
        ia.set_points_as_corners([LEFT * 1.35 + UP * 0.72, LEFT * 0.50 + UP * 0.60,
                                  LEFT * 0.20 + DOWN * 0.02, LEFT * 0.06 + DOWN * 0.32])
        soma = Circle(radius=0.26, stroke_color=PRIM, stroke_width=2.6,
                      fill_color=PRIM, fill_opacity=0.88).move_to(RIGHT * 0.16 + DOWN * 0.58)
        bouton = Circle(radius=0.09, stroke_color=WARN, stroke_width=1.8,
                        fill_color=WARN, fill_opacity=1).move_to(LEFT * 0.04 + DOWN * 0.38)
        motor_axon = VMobject(stroke_color=WARN, stroke_width=3.0)
        motor_axon.set_points_as_corners([RIGHT * 0.42 + DOWN * 0.58,
                                          RIGHT * 0.90 + DOWN * 0.60,
                                          RIGHT * 1.40 + DOWN * 0.60])
        return shell, cord, (ia, motor_axon, soma, bouton)

    def _icon_junction(self):
        """4. Motoneurone : axone puis jonction neuromusculaire (plaque motrice)."""
        axon = VMobject(stroke_color=WARN, stroke_width=3.2)
        axon.set_points_as_corners([LEFT * 1.30 + UP * 0.40, LEFT * 0.20 + UP * 0.40,
                                    RIGHT * 0.18 + UP * 0.18])
        bouton = Circle(radius=0.10, stroke_color=WARN, stroke_width=1.6,
                        fill_color=WARN, fill_opacity=1).move_to(RIGHT * 0.26 + UP * 0.10)
        fibre = RoundedRectangle(corner_radius=0.20, width=0.62, height=1.70,
                                 stroke_color=ANAT, stroke_width=2.6,
                                 fill_color=ANAT, fill_opacity=0.16)\
            .move_to(RIGHT * 0.78 + UP * 0.06)
        plica = VGroup(*[Line(RIGHT * 0.47 + UP * y, RIGHT * 0.58 + UP * (y + 0.18),
                              color=ANAT, stroke_width=1.5)
                         for y in (-0.10, 0.14)])
        nts = VGroup(*[Dot(radius=0.042, color=SEC).move_to(x)
                       for x in (RIGHT * 0.33 + DOWN * 0.02, RIGHT * 0.40 + UP * 0.10,
                                 RIGHT * 0.33 + UP * 0.22)])
        return VGroup(axon, fibre, plica, bouton), fibre, bouton, nts

    def _icon_contract(self):
        """5. Le même muscle, raccourci (contraction)."""
        body = RoundedRectangle(corner_radius=0.30, width=1.62, height=0.78,
                                stroke_color=SEC, stroke_width=2.8,
                                fill_color=SEC, fill_opacity=0.16)
        fibres = VGroup(*[Line(LEFT * 0.62 + UP * y, RIGHT * 0.62 + UP * y,
                               color=SEC, stroke_width=1.3) for y in (-0.22, 0.0, 0.22)])
        return VGroup(body, fibres)

    # ---------------------------------------------------------------- montage
    def construct(self):
        clock = {"t": 0.0}

        def P(*anims, run_time=1.0, **kw):
            clock["t"] += run_time
            self.play(*anims, run_time=run_time, **kw)

        def W(t):
            clock["t"] += t
            self.wait(t)

        # ============================================================ 0) CONSTRUCTION + MISE EN PAGE
        # Tous les objets sont bâtis AVANT l'animation : la disposition (gauche -> droite,
        # premier élément à gauche) est ainsi figée et rien ne saute en cours de route.
        g1, muscle1, tendon1, hammer = self._icon_stretch()
        g2, lens2, trace = self._icon_receptor()
        shell, cord, (ia_path, motor_axon, soma, bouton) = self._icon_cord()
        g4, fibre4, jbouton, nts = self._icon_junction()
        g5 = self._icon_contract()

        steps = [(g1, muscle1), (g2, lens2), (shell, cord), (g4, fibre4), (g5, g5[0])]
        for mob, _ in steps:
            mob.scale(ICON_SCALE)
        gap = (SPAN - sum(m.width for m, _ in steps)) / 4.0
        x = -SPAN / 2.0
        centers = []
        for mob, anchor in steps:
            mob.shift(np.array([x - mob.get_left()[0], 0.0, 0.0]))
            mob.shift(np.array([0.0, ROW_Y - anchor.get_center()[1], 0.0]))
            centers.append(anchor.get_center()[0])
            x += mob.width + gap

        t_s = [
            self._head("1 · Étirement", ANAT),
            self._head("2 · Potentiel\nde récepteur", BIO),
            self._head("3 · Synapse\ndirecte", PRIM),
            self._head("4 · Motoneurone", WARN),
            self._head("5 · Contraction", SEC),
        ]
        c_s = [
            self._body("marteau sur le tendon"),
            self._body("fuseau neuromusculaire"),
            self._body("corne ventrale de la moelle"),
            self._body("jonction neuromusculaire"),
            self._body("contraction du même muscle"),
        ]
        for i in range(5):
            t_s[i].move_to(RIGHT * centers[i] + UP * TITLE_Y)
            c_s[i].move_to(RIGHT * centers[i] + UP * CAP_Y)

        # ============================================================ 1) TITRE
        title = self.title("Arc réflexe myotatique", color=ANAT, font_size=42)
        parts = ["Arc réflexe : Ia", "moelle", "moteur", "muscle"]
        sub_row = VGroup()
        for i, p in enumerate(parts):
            sub_row.add(self._body(p, MUTED, 21))
            if i < len(parts) - 1:
                sub_row.add(self._mini_arrow())
        sub_row.arrange(RIGHT, buff=0.16).next_to(title, DOWN, buff=0.26)

        P(Write(title), run_time=1.3)
        P(FadeIn(sub_row, shift=UP * 0.15), run_time=0.7)            # t = 2.0

        # axe du sens du message (annonce la lecture de gauche à droite)
        rail = self.flow_arrow(LEFT * 6.55 + UP * -1.22, RIGHT * 6.55 + UP * -1.22,
                               color=MUTED, stroke_width=2.4)
        rail_lbl = self._body("sens du message nerveux", MUTED, 13)\
            .move_to(UP * -1.53)

        P(GrowFromCenter(rail_lbl), Create(rail), run_time=0.9)      # t = 2.9
        W(0.5)                                                       # t = 3.4

        # ============================================================ 2) ÉTIREMENT
        P(FadeIn(g1, scale=0.85), run_time=0.9)                    # t = 4.3
        pivot = hammer[0].get_start()
        P(Rotate(hammer, 0.36, about_point=pivot), run_time=0.5)   # t = 4.8
        P(Flash(tendon1.get_right(), color=ANAT, line_length=0.24,
                num_lines=12, flash_radius=0.36), run_time=0.6)    # t = 5.4
        P(Rotate(hammer, -0.36, about_point=pivot), run_time=0.4)  # t = 5.8

        out_l = self.flow_arrow(muscle1.get_left(), muscle1.get_left() + LEFT * 0.50,
                                color=ANAT, stroke_width=3)
        out_r = self.flow_arrow(tendon1.get_right(), tendon1.get_right() + RIGHT * 0.50,
                                color=ANAT, stroke_width=3)
        P(muscle1.animate.stretch(1.14, 0), FadeIn(VGroup(out_l, out_r)), run_time=0.9)
        W(0.2)                                                     # t = 6.9
        P(FadeIn(t_s[0]), FadeIn(c_s[0], shift=UP * 0.15), run_time=0.6)   # t = 7.5

        # ============================================================ 3) POTENTIEL DE RÉCEPTEUR
        a1 = self._link(tendon1, lens2, BIO, sw=4.2)
        P(Create(a1), run_time=0.5)                                # t = 7.3
        pulse = Dot(radius=0.09, color=WARN).move_to(a1.get_start())
        P(pulse.animate.move_to(a1.get_end()), run_time=0.6)       # t = 7.9
        W(0.3)                                                     # t = 8.2

        P(FadeIn(g2, scale=0.85), run_time=0.8)                    # t = 9.0
        P(Create(trace), run_time=1.2)                             # t = 10.2
        W(0.4)                                                     # t = 10.6
        P(FadeIn(t_s[1]), FadeIn(c_s[1], shift=UP * 0.15), run_time=0.6)   # t = 11.1
        W(0.4)                                                     # t = 11.5

        # ============================================================ 4) VOIE Ia + GANGLION
        a2 = self._link(lens2, cord, BIO, sw=4.6)
        P(Create(a2), run_time=0.9)                                # t = 12.6

        gang = Circle(radius=0.155, stroke_color=WARN, stroke_width=2.4,
                      fill_color=WARN, fill_opacity=0.28).move_to(a2.get_center())
        gang_lbl = self._body("Ganglion de la\nracine dorsale", MUTED, 14)\
            .move_to(a2.get_center() + DOWN * 0.62 + LEFT * 0.30)
        leader = Line(gang.get_bottom() + LEFT * 0.12, gang_lbl.get_top(),
                      stroke_width=1.2, color=MUTED)
        ia_lbl = self._body("neurone\nsensitif Ia", BIO, 14)\
            .move_to(a2.get_center() + UP * 0.44 + LEFT * 0.34)
        for lbl in (gang_lbl, ia_lbl):
            lbl.set_z_index(6)

        P(FadeIn(gang, scale=0.6), FadeIn(gang_lbl), Create(leader), run_time=0.8)
        P(FadeIn(ia_lbl), run_time=0.6)                            # t = 14.0
        P(pulse.animate.move_to(a2.get_end()), run_time=1.0)       # t = 15.0
        W(0.4)                                                     # t = 15.4

        # ============================================================ 5) MOELLE ÉPINIÈRE
        P(FadeIn(shell, scale=0.92), run_time=1.0)                 # t = 16.4
        W(0.3)                                                     # t = 16.7
        P(Create(ia_path), run_time=0.9)                           # t = 17.6
        P(GrowFromCenter(soma), Create(motor_axon), run_time=0.8)  # t = 18.4
        P(FadeIn(t_s[2]), FadeIn(c_s[2], shift=UP * 0.15), run_time=0.7)   # t = 19.1
        W(0.4)                                                     # t = 19.5

        # ============================================================ 6) SYNAPSE MONOSYNAPTIQUE
        syn_core = VGroup(soma, bouton)
        P(FadeIn(bouton, scale=2.2), run_time=0.5)                 # t = 20.0
        P(Flash(bouton.get_center(), color=WARN, line_length=0.26,
                num_lines=14, flash_radius=0.36), run_time=0.4)    # t = 20.4
        P(self.emphasize(syn_core, times=1.4), run_time=1.4)       # t = 21.8
        W(0.4)                                                     # t = 22.2

        badge_txt = VGroup(
            Text("MONOSYNAPTIQUE", font=FONT_HEADING, weight=BOLD,
                 color=WARN, font_size=25),
            self._body("une seule synapse, aucun interneurone", MUTED, 15),
        ).arrange(DOWN, buff=0.12)
        badge = self.glass_card(badge_txt, color=WARN, padding=0.26).move_to(DOWN * 2.55)

        P(FadeIn(badge, shift=UP * 0.2), run_time=0.9)             # t = 23.1
        W(0.8)                                                     # t = 23.9

        # ============================================================ 7) MOTONEURONE + JONCTION
        a3 = self._link(cord, fibre4, WARN, sw=4.6)
        P(Create(a3), run_time=0.7)                                # t = 24.8

        P(FadeIn(g4, scale=0.85), run_time=0.8)                    # t = 25.6
        P(pulse.animate.move_to(a3.get_end()), run_time=1.1)       # t = 26.7
        P(FadeOut(pulse), run_time=0.3)                            # t = 27.0
        P(FadeIn(nts, scale=0.4), Flash(jbouton.get_center(), color=SEC,
                                        line_length=0.22, num_lines=10,
                                        flash_radius=0.32), run_time=0.8)  # t = 27.8
        P(FadeIn(t_s[3]), FadeIn(c_s[3], shift=UP * 0.15), run_time=0.7)   # t = 28.5
        W(0.5)                                                     # t = 29.0

        # ============================================================ 8) CONTRACTION
        a4 = self._link(fibre4, g5[0], SEC, sw=4.6)
        P(Create(a4), run_time=0.6)                                # t = 29.6

        P(FadeIn(g5, scale=0.85), run_time=0.9)                    # t = 30.5
        half = 1.62 * 0.70 / 2.0
        in_l = self.flow_arrow(np.array([centers[4] - half - 0.44, ROW_Y, 0.0]),
                               np.array([centers[4] - half - 0.06, ROW_Y, 0.0]),
                               color=SEC, stroke_width=3)
        in_r = self.flow_arrow(np.array([centers[4] + half + 0.44, ROW_Y, 0.0]),
                               np.array([centers[4] + half + 0.06, ROW_Y, 0.0]),
                               color=SEC, stroke_width=3)
        P(g5.animate.stretch(0.70, 0).stretch(1.28, 1),
          FadeIn(VGroup(in_l, in_r)), run_time=1.4)                # t = 31.9
        P(FadeIn(t_s[4]), FadeIn(c_s[4], shift=UP * 0.15), run_time=0.7)   # t = 32.6
        W(0.5)                                                     # t = 33.1

        # ============================================================ 9) SYNTHÈSE
        stmt1 = Text("Synapse directe Ia / motoneurone : le réflexe est monosynaptique",
                     font=FONT_BODY, color=TXT, font_size=22).move_to(DOWN * 3.20)
        stmt2 = Text("Trajet spinal : le message ne passe pas par le cerveau.",
                     font=FONT_BODY, color=MUTED, font_size=19).move_to(DOWN * 3.68)
        P(FadeIn(stmt1, shift=UP * 0.2), run_time=0.9)             # t = 34.1
        P(FadeIn(stmt2, shift=UP * 0.2), run_time=0.8)             # t = 34.9
        W(1.0)                                                     # t = 35.9

        # ============================================================ 10) BALAYAGE FINAL (LTR)
        runner = Dot(radius=0.09, color=WARN).move_to(RIGHT * centers[0] + UP * ROW_Y)
        P(FadeIn(runner, scale=0.5), run_time=0.4)                 # t = 36.5
        for c in centers[1:]:
            P(runner.animate.move_to(RIGHT * c + UP * ROW_Y), run_time=0.56)  # +2.24
        # t = 38.98
        P(FadeOut(runner), run_time=0.3)                           # t = 39.18
        W(0.4)                                                     # t = 39.58

        # ============================================================ 11) RAPPEL + SORTIE
        P(self.emphasize(syn_core, times=1.3), run_time=1.3)       # t = 40.88
        W(1.1)                                                     # t = 41.98
        P(*[FadeOut(m) for m in self.mobjects], run_time=1.2)      # t = 43.68
        W(0.82)                                                    # t = 44.5

        print(f"\n[S06] DUREE_PLANIFIEE = {clock['t']:.2f} s\n")
