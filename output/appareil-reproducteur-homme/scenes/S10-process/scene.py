# -*- coding: utf-8 -*-
"""
S10 — Le trajet en quatre segments (Manim CE, fond navy, LTR)

Schéma linéaire : à gauche, coupe de testicule simplifiée avec la station
amont (« tube droit → rete testis → canaux efférents ») juste avant la sortie.
Puis quatre nœuds numérotés orange — 1 épididyme (boucle compacte),
2 canal déférent (« ≈ 40 cm »), 3 canal éjaculateur (court),
4 urètre (prostate et pénis schématiques). Un point crème (spermatozoïde)
parcourt le trajet en laissant un trait orange ; la station active est
entourée d'un cercle crème (Circumscribe). Légende crème en bas.
Durée cible : 40,5 s (somme des run_time ≈ 40,5).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "engines" / "manim"))

from manim import *  # noqa: F403,E402
from eduai_style import EduaiScene, THEME, body_font, heading_font  # noqa: E402,F403

CREME = THEME["creme"]
ORANGE = THEME["primary"]
ORANGE60 = THEME["o60"]
SURFACE = THEME["surface"]
MUTED = THEME["muted"]
DEEP_TXT = THEME["bg"]


def txt(s, size=26, color=None, bold=False, font=None):
    return Text(
        s,
        font=font or body_font(s),
        weight=BOLD if bold else NORMAL,
        color=color or CREME,
        font_size=size,
    )


class S10ProcessScene(EduaiScene):
    """Le trajet en quatre segments — domaine biology, LTR."""

    def construct(self):
        # --- titre (1,0 s) -------------------------------------------------
        title = self.title("Le trajet en quatre segments")
        self.play(Write(title), run_time=1.0)

        # --- coupe de testicule simplifiée (0,6 s = 18 images @30fps) -----
        testis = Ellipse(width=2.3, height=3.3, color=CREME, stroke_width=4,
                         fill_color=SURFACE, fill_opacity=1)
        testis.move_to(LEFT * 5.8 + UP * 0.55)
        # pelotes de tubules (coil simplifié)
        coils = VGroup(
            Circle(radius=0.27, color=ORANGE, stroke_width=4).move_to(LEFT * 6.55 + UP * 1.25),
            Circle(radius=0.23, color=ORANGE, stroke_width=4).move_to(LEFT * 6.25 + UP * 0.62),
            Circle(radius=0.25, color=ORANGE, stroke_width=4).move_to(LEFT * 6.6 + UP * 0.05),
        )
        # tubes droits : du coil vers le rete
        rete_pos = LEFT * 5.45 + UP * 1.95
        tubes_droits = VGroup(
            Line(LEFT * 6.45 + UP * 1.45, rete_pos + LEFT * 0.3 + DOWN * 0.08, color=CREME, stroke_width=4),
            Line(LEFT * 6.3 + UP * 0.85, rete_pos + LEFT * 0.35 + DOWN * 0.18, color=CREME, stroke_width=4),
        )
        # rete testis : réseau central aplati
        rete = Ellipse(width=0.95, height=0.42, color=CREME, stroke_width=3,
                       fill_color=CREME, fill_opacity=0.9)
        rete.move_to(rete_pos)
        # canaux efférents : sortie du testicule vers la station 1
        eff_pos = LEFT * 4.45 + UP * 1.5
        canaux = VGroup(
            Line(rete_pos + RIGHT * 0.4 + UP * 0.05, eff_pos + UP * 0.12, color=ORANGE, stroke_width=5),
            Line(rete_pos + RIGHT * 0.35 + DOWN * 0.15, eff_pos + DOWN * 0.12, color=ORANGE, stroke_width=5),
        )
        self.play(Create(testis), Create(coils), run_time=0.6)

        # --- étiquettes de la station amont (stagger 6 images = 0,2 s) -----
        lab_tube = txt("tube droit", 20, CREME).move_to(LEFT * 6.28 + UP * 2.3)
        lab_rete = txt("rete testis", 20, ORANGE60).move_to(LEFT * 5.05 + UP * 2.52)
        lab_eff = txt("canaux\nefférents", 19, ORANGE).move_to(LEFT * 4.85 + UP * 0.75)
        self.play(
            LaggedStart(
                Create(tubes_droits), Create(rete), Create(canaux),
                lag_ratio=0.35,
            ),
            run_time=0.7,
        )
        self.play(
            LaggedStart(FadeIn(lab_tube), FadeIn(lab_rete), FadeIn(lab_eff), lag_ratio=0.45),
            run_time=0.8,
        )

        # --- prostate et pénis schématiques (derrière le nœud 4) -----------
        prostate = Ellipse(width=1.7, height=1.15, color=MUTED, stroke_width=3,
                           fill_color=SURFACE, fill_opacity=1)
        prostate.move_to(RIGHT * 4.35 + UP * 0.55)
        penis = RoundedRectangle(width=2.3, height=0.55, corner_radius=0.27,
                                 color=CREME, stroke_width=3.5,
                                 fill_color=SURFACE, fill_opacity=1)
        penis.rotate(-25 * DEGREES, about_point=ORIGIN)
        penis.move_to(RIGHT * 6.05 + UP * 0.05)
        prostate_lab = txt("prostate", 20, MUTED).move_to(RIGHT * 4.35 + UP * 1.5)
        self.play(FadeIn(prostate, scale=0.8), FadeIn(penis, scale=0.8), FadeIn(prostate_lab), run_time=0.6)

        # --- les quatre nœuds numérotés (LaggedStart, écart 6 images) ------
        Y = 0.55
        xs = [-3.4, -0.9, 1.3, 3.6]
        names = ["Épididyme", "Canal\ndéférent", "Canal\néjaculateur", "Urètre"]
        nodes, node_numbers, node_labels = [], [], []
        for i, (x, name) in enumerate(zip(xs, names)):
            grp = VGroup()
            if i == 0:  # boucle compacte de l'épididyme
                grp.add(Circle(radius=0.63, color=ORANGE, stroke_width=4).move_to(RIGHT * x + UP * Y))
                grp.add(Circle(radius=0.5, color=ORANGE, stroke_width=3).move_to(RIGHT * x + UP * Y))
            circ = Circle(radius=0.42, color=ORANGE, stroke_width=4,
                          fill_color=ORANGE, fill_opacity=1).move_to(RIGHT * x + UP * Y)
            num = txt(str(i + 1), 38, CREME, bold=True, font=heading_font("1"))
            num.move_to(RIGHT * x + UP * Y)
            grp.add(circ, num)
            grp.set_z_index(5)  # les chiffres restent au-dessus des flèches
            nodes.append(grp)
            node_numbers.append(num)
            lab = txt(name, 24, CREME, bold=True).move_to(RIGHT * x + DOWN * 0.98)
            node_labels.append(lab)
        self.play(
            LaggedStart(*[FadeIn(n, scale=0.6) for n in nodes], lag_ratio=0.3),
            run_time=1.2,
        )
        self.play(
            LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in node_labels], lag_ratio=0.3),
            run_time=1.0,
        )

        # --- couloir du canal déférent + flèches courbes (400 ms chacune) --
        corridor = VGroup(
            Line(RIGHT * (xs[0] + 0.5) + UP * (Y + 0.17), RIGHT * (xs[1] - 0.5) + UP * (Y + 0.17),
                 color=CREME, stroke_width=4),
            Line(RIGHT * (xs[0] + 0.5) + UP * (Y - 0.17), RIGHT * (xs[1] - 0.5) + UP * (Y - 0.17),
                 color=CREME, stroke_width=4),
        )
        lab_40 = txt("≈ 40 cm", 26, ORANGE60, bold=True)
        lab_40.next_to(corridor, UP, buff=0.22)
        arrows = VGroup()
        pts = [eff_pos, *[RIGHT * x + UP * Y for x in xs]]
        for a, b in zip(pts[:-1], pts[1:]):
            # flèche de sortie des canaux efférents puis entre stations
            if a is eff_pos:
                arrows.add(self.flow_arrow(a + RIGHT * 0.1, b + LEFT * 0.75 + UP * 0.15))
            else:
                arrows.add(self.flow_arrow(a + RIGHT * 0.45, b + LEFT * 0.45))
        corridor.set_z_index(1)
        # tube de l'urètre à travers prostate/pénis jusqu'à la sortie
        uretre_tube = Line(RIGHT * xs[3] + UP * Y, RIGHT * 6.45 + DOWN * 0.28,
                           color=CREME, stroke_width=6)
        uretre_tube.set_z_index(1)
        self.play(
            LaggedStart(
                Create(corridor), FadeIn(lab_40),
                *[Create(a) for a in arrows], Create(uretre_tube),
                lag_ratio=0.22,
            ),
            run_time=1.6,
        )

        # --- le point crème (spermatozoïde) et son trait orange ------------
        start = LEFT * 6.55 + UP * 1.25
        dot = Dot(point=start, radius=0.11, color=CREME)
        dot.set_z_index(5)
        traced = TracedPath(dot.get_center, stroke_color=ORANGE, stroke_width=6)
        traced.set_z_index(4)
        self.play(FadeIn(dot, scale=0.5), run_time=0.4)
        self.add(traced)

        def jump(p1, p2, run_time):
            path = VMobject()
            path.set_points_smoothly([p1, p2])
            path.set_z_index(2)
            self.play(MoveAlongPath(dot, path), run_time=run_time)
            self.remove(path)

        def circ(mob):
            self.play(Circumscribe(mob, color=CREME, buff=0.16, run_time=0.8,
                                   fade_in=True, fade_out=True))

        # station amont : coil → rete → sortie
        jump(start, rete_pos, 1.2)
        circ(rete)
        self.wait(2.5)
        # → station 1 (épididyme)
        jump(rete_pos, eff_pos, 0.9)
        jump(eff_pos, RIGHT * xs[0] + UP * Y, 1.6)
        circ(nodes[0])
        self.wait(3.7)  # maturation
        # → station 2 (canal déférent)
        jump(RIGHT * xs[0] + UP * Y, RIGHT * xs[1] + UP * Y, 2.0)
        circ(nodes[1])
        self.wait(4.2)  # ≈ 40 cm, cordon spermatique
        # → station 3 (canal éjaculateur, court)
        jump(RIGHT * xs[1] + UP * Y, RIGHT * xs[2] + UP * Y, 2.0)
        circ(nodes[2])
        self.wait(3.2)
        # → station 4 (urètre) — pause d'1 s avant la légende
        jump(RIGHT * xs[2] + UP * Y, RIGHT * xs[3] + UP * Y, 2.0)
        circ(nodes[3])
        self.wait(1.0)
        # sortie par l'urètre (prostate → pénis)
        jump(RIGHT * xs[3] + UP * Y, RIGHT * 6.45 + DOWN * 0.28, 1.2)

        # --- légende complète en bas ---------------------------------------
        legend = txt(
            "tube droit → rete testis → canaux efférents → épididyme → "
            "canal déférent → canal éjaculateur → urètre",
            22, CREME,
        )
        if legend.width > 13.2:
            legend.scale_to_fit_width(13.2)
        legend.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(legend, shift=UP * 0.2), run_time=1.2)
        self.wait(1.9)  # total ≈ 40,5 s
