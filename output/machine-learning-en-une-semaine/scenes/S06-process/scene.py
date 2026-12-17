# -*- coding: utf-8 -*-
"""
S06 — Jour 2 — La descente de gradient (Manim CE)
=================================================
Courbe du coût (Loss) en U tracée progressivement, point « modèle (θ) » qui descend
pas à pas vers le minimum global, flèche de pente (gradient) qui se réoriente et
raccourcit à chaque pas, puis η = 1 (vitesse d'apprentissage, exemple du livre).

Décisions scientifiques :
- Le déplacement est *discret* : 4 pas visibles, de longueur décroissante
  (convergence géométrique), pas de glisse continue — le sens pédagogique
  « pas à pas » prime sur l'esthétique.
- La flèche de pente est tangente à la courbe et pointe vers la descente ;
  sa longueur est proportionnelle à |pente|, donc elle s'annule au minimum.
- Seul nombre affiché : η = 1 (F07). Aucune graduation chiffrée sur les axes.
- Langue : français, LTR (voiceoverLanguage = fr).
"""
import pathlib
import sys

# remonte de scenes/<scene>/ jusqu'à la racine du studio (5 niveaux)
_ROOT = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(_ROOT / "engines" / "manim"))

import numpy as np  # noqa: E402
from manim import *  # noqa: E402,F403
from eduai_style import EduaiScene, THEME, FONT_HEADING, FONT_BODY  # noqa: E402

# ---------------------------------------------------------------------------
# Le thème partagé n'a pas de clé "data-science" : on extrait une palette LOCALE
# de THEME (aucun nouveau code hexadécimal, eduai_style.py non modifié).
# ---------------------------------------------------------------------------
DS = {
    "curve": THEME["primary"],     # courbe du coût
    "slope": THEME["warning"],     # flèche de pente (gradient)
    "point": THEME["secondary"],   # modèle (θ)
    "minimum": THEME["tertiary"],  # minimum global
    "axis": THEME["muted"],        # axes, légende, traces
    "text": THEME["text"],
}

# Cairo et Tajawal ne portent pas les lettres grecques : Pango affiche alors
# une boîte blanche « 03B8 » (θ) / « 03B7 » (η) sans repli vers une police du
# système. Les symboles mathématiques passent donc par une police qui les porte
# (présente sur Windows et vue par manimpango). Aucun autre texte n'est touché.
FONT_SYMBOL = "Segoe UI"


class S06ProcessScene(EduaiScene):
    """Jour 2 — La descente de gradient — 900 images @ 30 fps (30.0 s)."""

    TARGET = 30.0          # durée imposée par le storyboard
    X_MIN = 4.9            # abscisse du minimum (courbe de coût en U)
    K = 0.17               # courbure
    BASE = 0.55            # ordonnée du minimum (coordonnées données)
    STEPS = [1.2, 2.8, 3.8, 4.45, 4.9]   # positions successives du modèle

    # ------------------------------------------------------------- horloge
    def _play(self, *args, run_time=None, **kw):
        """self.play + horloge : _play(anims..., 1.2) ou _play(anims..., run_time=1.2)."""
        args = list(args)
        if run_time is None and args and isinstance(args[-1], (int, float)):
            run_time = float(args.pop())
        run_time = 1.0 if run_time is None else run_time
        self.play(*args, run_time=run_time, **kw)
        self._clock += run_time

    def _wait(self, seconds):
        if seconds > 0:
            self.wait(seconds)
            self._clock += seconds

    # ------------------------------------------------------------- géométrie
    def cost(self, t):
        """Fonction coût (Loss) illustrative, en U, minimum en t = X_MIN."""
        return self.K * (t - self.X_MIN) ** 2 + self.BASE

    def slope(self, t):
        """Pente de la courbe (= gradient de la fonction coût)."""
        return 2 * self.K * (t - self.X_MIN)

    def _slope_arrow(self, axes, t):
        """Flèche tangente orientée vers la descente, longueur ∝ |pente|."""
        p = axes.c2p(t, self.cost(t))
        v = axes.c2p(t + 1, self.cost(t) + self.slope(t)) - p
        n = np.linalg.norm(v)
        d = v / n if n > 1e-6 else RIGHT
        length = float(np.clip(0.10 + 0.58 * abs(self.slope(t)), 0.20, 1.55))
        return Arrow(
            p, p + d * length, buff=0, color=DS["slope"],
            stroke_width=6, max_tip_length_to_length_ratio=0.34,
        )

    # ------------------------------------------------------------- scène
    def construct(self):
        self._clock = 0.0

        # ================= 0. Titre (0 → 0.9) =================
        title = self.title("Jour 2 — La descente de gradient")
        self._play(Write(title), 0.9)
        self._wait(0.5)

        # ================= 1. Repère (1.4 → 2.4) =================
        axes = Axes(
            x_range=[0, 10, 1], y_range=[0, 6, 1],
            x_length=8.8, y_length=4.4,
            axis_config={
                "color": DS["axis"], "stroke_width": 2.5,
                "include_ticks": False, "include_numbers": False,
            },
            tips=True,
        ).move_to(DOWN * 0.35)
        self._play(Create(axes), 1.0)

        x_lab = Text("θ", font=FONT_SYMBOL, color=DS["text"], font_size=34)
        x_lab.next_to(axes.x_axis.get_end(), RIGHT, buff=0.22)
        y_lab = Text("Coût (Loss)", font=FONT_BODY, color=DS["text"], font_size=28)
        y_lab.next_to(axes.y_axis.get_end(), UP, buff=0.22)
        self._play(FadeIn(x_lab, shift=RIGHT * 0.15),
                   FadeIn(y_lab, shift=UP * 0.15), run_time=0.5)

        # ================= 2. Légende (2.9 → 3.5) =================
        # Bandeau bas-gauche, sous l'axe des x : dans la marge de gauche,
        # « pente (gradient) » chevauchait l'axe des y et le départ de la courbe.
        leg_dot = Dot(radius=0.085, color=DS["point"])
        leg_word = Text("modèle", font=FONT_BODY, color=DS["text"], font_size=24)
        leg_theta = Text("θ", font=FONT_SYMBOL, color=DS["text"], font_size=24)
        leg_row1 = VGroup(leg_dot, leg_word, leg_theta).arrange(RIGHT, buff=0.22)
        leg_theta.align_to(leg_word, DOWN)   # même ligne de base (aucune descendante)

        leg_arrow = Arrow(ORIGIN, RIGHT * 0.72, buff=0, color=DS["slope"],
                          stroke_width=5, max_tip_length_to_length_ratio=0.35)
        leg_arrow_txt = Text("pente (gradient)", font=FONT_BODY,
                             color=DS["text"], font_size=24)
        leg_row2 = VGroup(leg_arrow, leg_arrow_txt).arrange(RIGHT, buff=0.22)

        legend = VGroup(leg_row1, leg_row2).arrange(DOWN, buff=0.22,
                                                    aligned_edge=LEFT)
        legend.to_corner(DL, buff=0.25)
        self._play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in legend],
                               lag_ratio=0.35), 0.6)

        # ================= 3. Courbe du coût (3.5 → 5.9) =================
        curve = axes.plot(lambda t: self.cost(t), x_range=[0.35, 9.55],
                          color=DS["curve"], stroke_width=5.5)
        self._play(Create(curve), 2.4)
        self._wait(0.7)

        # La forme en U est le point de départ : on la souligne une fois.
        self._play(Circumscribe(curve, color=THEME["secondary"], buff=0.1,
                                run_time=1.1, fade_in=True, fade_out=True), 1.1)

        # ================= 4. Le modèle entre dans la pente (8.6 → 9.6) ===
        start = self.STEPS[0]
        dot = Dot(axes.c2p(start, self.cost(start)), radius=0.14,
                  color=DS["point"])
        halo = Circle(radius=0.30, stroke_color=DS["point"], stroke_width=2,
                      stroke_opacity=0.55).move_to(dot)
        dot_grp = VGroup(halo, dot)
        self._play(FadeIn(dot_grp, scale=0.6), 0.9)

        # ================= 5. Flèche de pente initiale (9.6 → 10.6) =====
        arrow = self._slope_arrow(axes, start)
        self._play(Create(arrow), 1.0)
        self._wait(1.0)

        # ================= 6. Descente PAS À PAS (10.6 → 17.7) ==========
        step_times = [
            (self.STEPS[0], self.STEPS[1], 1.6, 0.70),
            (self.STEPS[1], self.STEPS[2], 1.4, 0.65),
            (self.STEPS[2], self.STEPS[3], 1.15, 0.60),
            (self.STEPS[3], self.STEPS[4], 1.0, 0.00),
        ]
        trails = VGroup()
        for i, (x0, x1, run_time, pause) in enumerate(step_times):
            path = axes.plot(lambda t: self.cost(t), x_range=[x0, x1],
                             color=DS["curve"], stroke_width=1)
            trail = Dot(axes.c2p(x1, self.cost(x1)), radius=0.06,
                        color=DS["axis"], fill_opacity=0.9)
            trails.add(trail)
            anims = [MoveAlongPath(dot_grp, path), FadeIn(trail, scale=0.5)]
            if i < len(step_times) - 1:
                anims.append(Transform(arrow, self._slope_arrow(axes, x1)))
            else:
                # gradient → 0 au minimum : la flèche s'efface
                anims.append(FadeOut(arrow, scale=0.4))
            self._play(*anims, run_time=run_time)
            self._wait(pause)

        # ================= 7. Minimum global (16.1 → 18.0) ==============
        min_pt = axes.c2p(self.X_MIN, self.cost(self.X_MIN))
        drop = DashedLine(min_pt + DOWN * 0.05, axes.c2p(self.X_MIN, 0),
                          dash_length=0.09, color=DS["minimum"],
                          stroke_width=2.5)
        min_label = Text("Minimum global", font=FONT_HEADING, weight=BOLD,
                         color=DS["minimum"], font_size=28)
        min_label.next_to(axes.c2p(self.X_MIN, 0), DOWN, buff=0.20)
        self._play(
            Indicate(dot, color=DS["minimum"], scale_factor=1.6),
            Create(drop), FadeIn(min_label, shift=DOWN * 0.15),
            run_time=0.9,
        )
        self._wait(1.2)

        # ================= 8. η = 1 (18.9 → 20.1) =======================
        # « η = 1 » d'un seul tenant dans la police des symboles (même ligne de
        # base) ; la carte passe en haut à droite, sous la ligne du titre : en
        # bas à gauche elle recouvrait l'origine des axes (remplissage 0.92).
        eta_main = Text("η = 1", font=FONT_SYMBOL, weight=BOLD,
                        color=DS["slope"], font_size=40)
        eta_sub = Text("vitesse d'apprentissage", font=FONT_BODY,
                       color=THEME["muted"], font_size=24)
        eta_body = VGroup(eta_main, eta_sub).arrange(DOWN, buff=0.12,
                                                     aligned_edge=LEFT)
        eta_card = self.glass_card(eta_body, color=DS["slope"], padding=0.30)
        eta_card.to_corner(UR, buff=0.60).shift(DOWN * 0.75)
        self._play(FadeIn(eta_card, shift=UP * 0.20), 1.2)
        self._wait(1.0)

        # ================= 9. gradient ≈ 0 (20.8 → 22.1) =================
        grad_zero = Text("gradient ≈ 0", font=FONT_BODY, color=DS["slope"],
                         font_size=24)
        grad_zero.next_to(min_label, DOWN, buff=0.12)
        self._play(FadeIn(grad_zero, shift=DOWN * 0.12), 1.3)
        self._wait(1.0)

        # ================= 10. Image du randonneur (23.5 → 24.9) ========
        # Deux lignes (au lieu de trois) pour tenir entièrement sous l'axe des x :
        # le bloc de trois lignes chevauchait la flèche de l'axe et le label θ.
        # Corps 21 : la première ligne est longue, elle frôlerait « Minimum global ».
        hiker = VGroup(
            Text("Comme un randonneur dans le brouillard :", font=FONT_BODY,
                 color=DS["text"], font_size=21),
            Text("il rejoint le fond de la vallée.", font=FONT_BODY,
                 color=DS["curve"], font_size=21),
        ).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        hiker.to_corner(DR, buff=0.30)
        self._play(FadeIn(hiker, shift=UP * 0.2), 1.4)
        self._wait(0.9)

        # ================= 11. Respiration finale (25.5 → 30.0) =========
        self._play(Indicate(min_label, color=DS["curve"], scale_factor=1.10),
                   run_time=0.9)
        self._wait(0.7)

        self._play(*[FadeOut(m) for m in
                     [title, axes, x_lab, y_lab, legend, curve, dot_grp,
                      trails, drop, min_label, grad_zero, eta_card, hiker]],
                  run_time=1.4)
        self._wait(max(0.0, self.TARGET - self._clock))
        print(f"[S06] durée programmée : {self._clock:.2f} s "
              f"({round(self._clock * 30)} images @ 30 fps)")
