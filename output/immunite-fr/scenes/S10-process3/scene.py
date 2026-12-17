# -*- coding: utf-8 -*-
"""
S10 — Sélection et multiplication clonale (Manim CE)
Nuage de clones variés -> tri par l'antigène -> mitoses successives avec compteur ->
différenciation en effecteurs (plasmocytes / LTc) et cellules mémoire.
Durée cible : 26.5 s (direction LTR).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "engines" / "manim"))

from manim import *  # noqa: F403
from eduai_style import EduaiScene, THEME, FONT_BODY  # noqa: E402


class S10ProcessScene(EduaiScene):
    """Sélection clonale, amplification par mitoses et différenciation."""

    def construct(self):
        # 1) Titre (1.3 s)
        title = self.title("Sélection et multiplication clonale", color=THEME["biology"])
        self.play(Write(title), run_time=1.3)

        # 2) Répertoire de clones préexistants à gauche (4.5 s)
        clone_specs = [
            (-5.0, 1.35, "A", THEME["muted"], False),
            (-3.6, 1.55, "B", THEME["muted"], False),
            (-5.2, 0.05, "C", THEME["muted"], False),
            (-3.8, 0.20, "D*", THEME["primary"], True),   # clone complémentaire
            (-5.0, -1.25, "E", THEME["muted"], False),
            (-3.5, -1.10, "F", THEME["muted"], False),
            (-2.3, 1.15, "G", THEME["muted"], False),
            (-2.2, -0.75, "H", THEME["muted"], False),
        ]
        clones = VGroup()
        selected_idx = 3
        for x, y, lbl, col, is_match in clone_specs:
            c = Circle(
                radius=0.45,
                stroke_color=col, stroke_width=3 if is_match else 2,
                fill_color=THEME["raised"], fill_opacity=0.92,
            ).move_to([x, y, 0])
            t = Text(lbl.replace("*", ""), font=FONT_BODY, weight=BOLD, color=THEME["text"], font_size=20).move_to(c)
            # Petit récepteur en haut
            rec = Triangle(stroke_color=THEME["secondary"] if is_match else col, stroke_width=2.5).scale(0.14).next_to(c, RIGHT, buff=0.02) if is_match else Square(side_length=0.16, stroke_color=col, stroke_width=2).next_to(c, RIGHT, buff=0.02)
            clones.add(VGroup(c, t, rec))

        rep_lbl = Text(
            "Millions de clones préexistants",
            font=FONT_BODY, color=THEME["muted"], font_size=22,
        ).next_to(clones, DOWN, buff=0.35)

        self.play(
            LaggedStart(*[FadeIn(cl, scale=0.75) for cl in clones], lag_ratio=0.1),
            FadeIn(rep_lbl, shift=UP * 0.15),
            run_time=2.0,
        )

        # Antigène arrive et trie les clones
        ag = Star(
            n=5, outer_radius=0.32, inner_radius=0.15,
            stroke_color=THEME["danger"], stroke_width=2.5,
            fill_color=THEME["danger"], fill_opacity=0.9,
        ).move_to([-1.2, 2.1, 0])
        ag_txt = Text("Antigène", font=FONT_BODY, color=THEME["danger"], font_size=20).next_to(ag, UP, buff=0.12)
        ag_grp = VGroup(ag, ag_txt)

        phase1 = Text(
            "1. Sélection clonale : l'antigène retient le clone complémentaire",
            font=FONT_BODY, color=THEME["secondary"], font_size=22,
        ).to_edge(DOWN, buff=0.5)

        self.play(FadeIn(ag_grp, scale=0.8), FadeIn(phase1, shift=UP * 0.15), run_time=1.0)
        selected_clone = clones[selected_idx]
        self.play(ag_grp.animate.move_to(selected_clone.get_right() + RIGHT * 0.45), run_time=1.4)

        others = VGroup(*[clones[i] for i in range(len(clones)) if i != selected_idx])
        self.play(
            others.animate.set_opacity(0.18),
            selected_clone[0].animate.set_stroke(color=THEME["secondary"], width=5),
            self.emphasize(selected_clone, times=0.9),
            run_time=1.4,
        )

        # 3) Multiplication clonale par mitoses (7.5 s)
        self.play(
            FadeOut(others), FadeOut(rep_lbl),
            selected_clone.animate.move_to([-4.6, 0.2, 0]).scale(1.15),
            ag_grp.animate.move_to([-4.6, 1.35, 0]).scale(0.85),
            run_time=1.2,
        )

        phase2 = Text(
            "2. Multiplication clonale par mitoses successives",
            font=FONT_BODY, color=THEME["primary"], font_size=22,
        ).to_edge(DOWN, buff=0.5)

        count_tracker = ValueTracker(1)
        counter_lbl = Text("Clone : ", font=FONT_BODY, color=THEME["muted"], font_size=24)
        counter_num = Text("1", font=FONT_BODY, weight=BOLD, font_size=30, color=THEME["secondary"])
        counter_unit = Text(" cellule(s)", font=FONT_BODY, color=THEME["muted"], font_size=24)
        counter_grp = VGroup(counter_lbl, counter_num, counter_unit).arrange(RIGHT, buff=0.12).move_to([-0.8, 2.05, 0])

        def _update_count(m):
            val = int(round(count_tracker.get_value()))
            new_m = Text(str(val), font=FONT_BODY, weight=BOLD, font_size=30, color=THEME["secondary"]).move_to(m)
            m.become(new_m)

        counter_num.add_updater(_update_count)

        arr1 = self.flow_arrow([-3.8, 0.2, 0], [-2.5, 0.2, 0], color=THEME["primary"])
        self.play(ReplacementTransform(phase1, phase2), FadeIn(counter_grp), Create(arr1), run_time=1.0)

        # Pile de 8 cellules filles identiques
        daughter_grid = VGroup(*[
            VGroup(
                Circle(radius=0.3, stroke_color=THEME["secondary"], stroke_width=2.5, fill_color=THEME["raised"], fill_opacity=0.92),
                Text("D", font=FONT_BODY, weight=BOLD, color=THEME["text"], font_size=16),
            )
            for _ in range(8)
        ]).arrange_in_grid(rows=2, cols=4, buff=0.22).move_to([-0.85, 0.2, 0])
        for cell in daughter_grid:
            cell[1].move_to(cell[0])

        self.play(
            LaggedStart(*[FadeIn(c, scale=0.5) for c in daughter_grid], lag_ratio=0.18),
            count_tracker.animate.set_value(8),
            run_time=3.2,
        )
        mitose_note = Text("Même spécificité (même épitope)", font=FONT_BODY, color=THEME["muted"], font_size=19).next_to(daughter_grid, DOWN, buff=0.28)
        self.play(FadeIn(mitose_note, shift=UP * 0.1), run_time=0.8)
        self.wait(2.4)

        # 4) Différenciation en effecteurs et cellules mémoire (7.0 s)
        arr_eff = self.flow_arrow([0.9, 0.55, 0], [2.4, 1.15, 0], color=THEME["secondary"])
        arr_mem = self.flow_arrow([0.9, -0.15, 0], [2.4, -0.95, 0], color=THEME["primary"])

        eff_card = self.glass_card(
            VGroup(
                Text("Cellules effectrices", font=FONT_BODY, weight=BOLD, color=THEME["secondary"], font_size=22),
                Text("Plasmocytes (RIMH) / LTc (RIMC)", font=FONT_BODY, color=THEME["text"], font_size=18),
            ).arrange(DOWN, buff=0.1),
            color=THEME["secondary"], padding=0.22, width=4.0,
        ).move_to([4.5, 1.15, 0])

        mem_card = self.glass_card(
            VGroup(
                Text("Cellules mémoire", font=FONT_BODY, weight=BOLD, color=THEME["primary"], font_size=22),
                Text("Très longue durée de vie", font=FONT_BODY, color=THEME["text"], font_size=18),
            ).arrange(DOWN, buff=0.1),
            color=THEME["primary"], padding=0.22, width=4.0,
        ).move_to([4.5, -0.95, 0])

        phase3 = Text(
            "3. Différenciation : effecteurs immédiats + réserve mémoire",
            font=FONT_BODY, color=THEME["secondary"], font_size=22,
        ).to_edge(DOWN, buff=0.5)

        self.play(
            ReplacementTransform(phase2, phase3),
            Create(arr_eff), Create(arr_mem),
            FadeIn(eff_card, shift=RIGHT * 0.25),
            FadeIn(mem_card, shift=RIGHT * 0.25),
            run_time=2.5,
        )
        self.play(self.emphasize(eff_card, times=0.8), self.emphasize(mem_card, times=0.8), run_time=1.5)
        self.wait(5.9)

        # Nettoyage (0.8 s)
        counter_num.clear_updaters()
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
