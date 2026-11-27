"""
Scene 3 — Visual Intuition (1:30 - 2:40, ~70 seconds)
Show coordinate space, linear combinations (column picture of Ax = b),
and contrast the three solution cases:
  1. Unique Solution (lines cross / columns span R^2)
  2. No Solution (parallel lines / b off the span)
  3. Infinitely Many Solutions (coincident lines / b on the span)
"""

from manim import *
from theme import *


def play_scene3(scene: Scene):
    # NARRATION:
    # "There are two ways to see Ax = b. First, the row picture: each equation is a line.
    #  Second, the column picture: Ax is a linear combination of the columns of A!
    #  x1 times the first column [2, 1], plus x2 times the second column [1, -2],
    #  must land on the target vector b = [5, 0].
    #  Now look at the three possible outcomes for any 2x2 system:
    #  Case 1: Unique solution—two non-parallel lines meet at one point, and the columns span 2D space.
    #  Case 2: No solution—parallel lines never meet; the columns point along the same line, and b is off that line.
    #  Case 3: Infinitely many solutions—the two equations describe the exact same line, so every point on it works."

    header = make_title("Geometric Intuition", "Linear combinations & the 3 solution cases")
    header.to_corner(UL, buff=0.45)

    sub = show_subtitle(scene, None, "Column Picture: Ax = b means combining columns of A to reach b.")
    scene.play(FadeIn(header, shift=RIGHT * 0.2), run_time=1.0)

    # Part A: Column Picture (Linear Combination)
    plane = make_grid_axes(x_range=(-1, 6, 1), y_range=(-3, 4, 1), x_length=6.8, y_length=5.0)
    plane.shift(RIGHT * 2.1 + DOWN * 0.1)

    col_eq = VGroup(
        Text("x", font=FONT_MAIN, font_size=28, color=BLUE_PRIMARY),
        make_vector_2d("2", "1", c1=BLUE_PRIMARY, c2=BLUE_PRIMARY, font_size=26, bracket_color=BLUE_PRIMARY),
        Text("+", font=FONT_MAIN, font_size=28, color=TEXT_PRIMARY),
        Text("y", font=FONT_MAIN, font_size=28, color=AMBER_GOLD),
        make_vector_2d("1", "-2", c1=AMBER_GOLD, c2=AMBER_GOLD, font_size=26, bracket_color=AMBER_GOLD),
        Text("=", font=FONT_MAIN, font_size=28, color=TEXT_PRIMARY),
        make_vector_2d("5", "0", c1=EMERALD_GREEN, c2=EMERALD_GREEN, font_size=26, bracket_color=EMERALD_GREEN),
    ).arrange(RIGHT, buff=0.16).to_edge(LEFT, buff=0.45).shift(UP * 0.6)

    scene.play(Create(plane), FadeIn(col_eq), run_time=1.6)

    # Draw basis/column vectors a1 = (2, 1), a2 = (1, -2), target b = (5, 0)
    a1 = Arrow(plane.c2p(0, 0), plane.c2p(2, 1), buff=0, color=BLUE_PRIMARY, stroke_width=4.5)
    a2 = Arrow(plane.c2p(0, 0), plane.c2p(1, -2), buff=0, color=AMBER_GOLD, stroke_width=4.5)
    b_vec = Arrow(plane.c2p(0, 0), plane.c2p(5, 0), buff=0, color=EMERALD_GREEN, stroke_width=5)

    lbl_a1 = Text("a₁", font=FONT_MAIN, font_size=22, weight=BOLD, color=BLUE_PRIMARY).next_to(a1.get_end(), UP, buff=0.1)
    lbl_a2 = Text("a₂", font=FONT_MAIN, font_size=22, weight=BOLD, color=AMBER_GOLD).next_to(a2.get_end(), DOWN, buff=0.1)
    lbl_b = Text("b = (5, 0)", font=FONT_MAIN, font_size=20, weight=BOLD, color=EMERALD_GREEN).next_to(b_vec.get_end(), UP, buff=0.15)

    scene.play(GrowArrow(a1), FadeIn(lbl_a1), GrowArrow(a2), FadeIn(lbl_a2), run_time=1.6)
    scene.play(GrowArrow(b_vec), FadeIn(lbl_b), run_time=1.4)
    scene.wait(2.0)

    # Animate scaling a1 by 2 and adding a2 tip-to-tail
    sub = show_subtitle(scene, sub, "Scaling a₁ by 2 and adding 1·a₂ tip-to-tail lands directly on b!")
    a1_scaled = Arrow(plane.c2p(0, 0), plane.c2p(4, 2), buff=0, color=BLUE_PRIMARY, stroke_width=4.5)
    a2_shifted = Arrow(plane.c2p(4, 2), plane.c2p(5, 0), buff=0, color=AMBER_GOLD, stroke_width=4.5)

    scene.play(Transform(a1, a1_scaled), lbl_a1.animate.move_to(plane.c2p(2.2, 1.5)), run_time=1.5)
    scene.play(Transform(a2, a2_shifted), lbl_a2.animate.move_to(plane.c2p(4.8, 1.2)), run_time=1.5)
    scene.wait(2.5)

    # Clear Part A for the 3-case comparison
    scene.play(
        FadeOut(VGroup(plane, col_eq, a1, a2, b_vec, lbl_a1, lbl_a2, lbl_b)),
        run_time=1.0,
    )

    # Part B: Three Solution Cases side-by-side
    sub = show_subtitle(scene, sub, "Every 2×2 linear system falls into one of three geometric cases.")

    cases = []
    titles = [
        ("1. Unique Solution", EMERALD_GREEN, "Lines intersect at 1 point\nColumns span all of ℝ²"),
        ("2. No Solution", CORAL_RED, "Parallel lines never meet\nb is off the column span"),
        ("3. Infinitely Many", AMBER_GOLD, "Coincident (same) line\nEvery point on line works"),
    ]

    for idx, (t_str, col, desc_str) in enumerate(titles):
        ax = Axes(
            x_range=[-2, 3, 1],
            y_range=[-2, 3, 1],
            x_length=3.2,
            y_length=2.8,
            axis_config={"stroke_color": AXIS_COLOR, "stroke_width": 1.5, "include_ticks": False},
        )
        if idx == 0:
            l1 = ax.plot(lambda x: 2 - x, x_range=[-0.5, 2.5], color=BLUE_PRIMARY, stroke_width=3.5)
            l2 = ax.plot(lambda x: 0.6 * x, x_range=[-1.5, 2.5], color=CORAL_RED, stroke_width=3.5)
            extra = Dot(ax.c2p(1.25, 0.75), color=EMERALD_GREEN, radius=0.09)
        elif idx == 1:
            l1 = ax.plot(lambda x: 1.5 - 0.8 * x, x_range=[-1.2, 2.5], color=BLUE_PRIMARY, stroke_width=3.5)
            l2 = ax.plot(lambda x: 0.2 - 0.8 * x, x_range=[-1.5, 2.2], color=CORAL_RED, stroke_width=3.5)
            extra = VMobject()
        else:
            l1 = ax.plot(lambda x: 1.2 - 0.7 * x, x_range=[-1.5, 2.5], color=BLUE_PRIMARY, stroke_width=5.0)
            l2 = ax.plot(lambda x: 1.2 - 0.7 * x, x_range=[-1.5, 2.5], color=AMBER_GOLD, stroke_width=2.2)
            extra = VMobject()

        t_mob = Text(t_str, font=FONT_MAIN, font_size=22, weight=BOLD, color=col)
        d_mob = Text(desc_str, font=FONT_MAIN, font_size=17, color=TEXT_MUTED, line_spacing=1.2)
        card_content = VGroup(t_mob, ax, l1, l2, extra, d_mob)
        t_mob.next_to(ax, UP, buff=0.22)
        d_mob.next_to(ax, DOWN, buff=0.22)

        box = RoundedRectangle(
            corner_radius=0.16,
            width=3.9,
            height=4.7,
            stroke_color=col,
            stroke_width=1.8,
            fill_color=SUBTITLE_BG,
            fill_opacity=0.65,
        ).move_to(card_content.get_center())
        cases.append(VGroup(box, card_content))

    row = VGroup(*cases).arrange(RIGHT, buff=0.4).move_to(DOWN * 0.15)

    for i, c in enumerate(cases):
        scene.play(FadeIn(c, shift=UP * 0.2), run_time=1.3)
        scene.wait(1.5)

    scene.wait(3.5)
    scene.play(FadeOut(VGroup(header, row, sub)), run_time=1.0)


class Scene3Intuition(Scene):
    def construct(self):
        self.camera.background_color = BG_COLOR
        play_scene3(self)
