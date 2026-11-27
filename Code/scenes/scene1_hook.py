"""
Scene 1 — Hook / Context (0:10 - 0:45, ~35 seconds)
Engaging visual scenario: two constraints / paths in 2D space.
Asks when a system locks onto a single answer vs. no answer vs. infinitely many.
"""

from manim import *
from theme import *


def play_scene1(scene: Scene):
    # NARRATION:
    # "Imagine two autonomous drones flying over a city grid.
    #  Each drone follows a strict linear path—a straight-line constraint.
    #  If we want them to rendezvous at a single checkpoint, their paths must cross.
    #  But what if their paths are parallel? Or what if they lie on the exact same line?
    #  Understanding when a system locks onto one answer—versus none, or infinitely many—
    #  is the heart of solving Ax = b."

    header = make_title("The Rendezvous Problem", "Two linear constraints in 2D space")
    header.to_corner(UL, buff=0.45)

    plane = make_grid_axes(x_range=(-3, 6, 1), y_range=(-2, 5, 1), x_length=7.2, y_length=5.2)
    plane.shift(RIGHT * 1.8 + DOWN * 0.1)

    sub = show_subtitle(scene, None, "Imagine two drones following straight-line paths in 2D space.")
    scene.play(FadeIn(header, shift=RIGHT * 0.2), Create(plane), run_time=1.6)
    scene.wait(1.5)

    # Path 1: 2x + y = 5  => y = 5 - 2x
    line1 = plane.plot(lambda x: 5 - 2 * x, x_range=[0.2, 3.3], color=BLUE_PRIMARY, stroke_width=4)
    label1 = Text("Path 1: 2x + y = 5", font=FONT_MAIN, font_size=22, color=BLUE_PRIMARY)
    label1.to_corner(UL, buff=0.45).shift(DOWN * 1.4)

    # Path 2: x - 2y = 0 => y = 0.5 * x
    line2 = plane.plot(lambda x: 0.5 * x, x_range=[-1.5, 5.2], color=CORAL_RED, stroke_width=4)
    label2 = Text("Path 2: x - 2y = 0", font=FONT_MAIN, font_size=22, color=CORAL_RED)
    label2.next_to(label1, DOWN, aligned_edge=LEFT, buff=0.25)

    sub = show_subtitle(scene, sub, "Each path is a linear equation—a constraint on (x, y).")
    scene.play(Create(line1), FadeIn(label1, shift=RIGHT * 0.15), run_time=1.6)
    scene.play(Create(line2), FadeIn(label2, shift=RIGHT * 0.15), run_time=1.6)
    scene.wait(1.5)

    # Intersection at (2, 1)
    dot = Dot(plane.c2p(2, 1), color=EMERALD_GREEN, radius=0.11)
    ring = Circle(radius=0.24, color=EMERALD_GREEN, stroke_width=2.5).move_to(dot.get_center())
    hit_label = Text("Unique Rendezvous (2, 1)", font=FONT_MAIN, font_size=20, weight=BOLD, color=EMERALD_GREEN)
    hit_label.next_to(dot, UR, buff=0.18)

    sub = show_subtitle(scene, sub, "Here, the paths cross at one exact point: a unique solution.")
    scene.play(FadeIn(dot, scale=0.5), Create(ring), FadeIn(hit_label), run_time=1.4)
    scene.wait(2.5)

    # Now ask the hook question: what if parallel or identical?
    sub = show_subtitle(scene, sub, "But what if the paths are parallel... or the exact same line?")
    line2_parallel = plane.plot(lambda x: 3 - 2 * x, x_range=[-0.5, 2.4], color=AMBER_GOLD, stroke_width=4)
    q_box = RoundedRectangle(
        corner_radius=0.15,
        width=4.6,
        height=2.0,
        stroke_color=AMBER_GOLD,
        stroke_width=2.0,
        fill_color=SUBTITLE_BG,
        fill_opacity=0.9,
    ).to_edge(LEFT, buff=0.45).shift(DOWN * 1.1)
    q_text = Text(
        "Key Question:\nWhen does a linear system\nlock onto 1 solution,\n0 solutions, or ∞ solutions?",
        font=FONT_MAIN,
        font_size=21,
        color=TEXT_PRIMARY,
        line_spacing=1.25,
    ).move_to(q_box.get_center())

    scene.play(
        FadeOut(dot),
        FadeOut(ring),
        FadeOut(hit_label),
        Transform(line2, line2_parallel),
        run_time=1.6,
    )
    scene.play(FadeIn(q_box), Write(q_text), run_time=1.8)
    scene.wait(4.5)

    scene.play(
        FadeOut(VGroup(header, plane, line1, line2, label1, label2, q_box, q_text, sub)),
        run_time=1.0,
    )


class Scene1Hook(Scene):
    def construct(self):
        self.camera.background_color = BG_COLOR
        play_scene1(self)
