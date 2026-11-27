"""
Scene 5 — Interpretation (3:55 - 4:35, ~40 seconds)
Connect the solved values x = (2, 1) back to the geometry:
  - Row picture: exact intersection at (2, 1)
  - Column picture: 2*a1 + 1*a2 = b = (5, 0)
"""

from manim import *
from theme import *


def play_scene5(scene: Scene):
    # NARRATION:
    # "What do x = 2 and y = 1 mean geometrically?
    #  In the row picture, (2, 1) is the exact coordinate where both constraint lines cross.
    #  In the column picture, 2 and 1 are the exact weights needed to stretch and add
    #  the columns of A so they land squarely on the target b = (5, 0).
    #  Algebra and geometry are telling the exact same story."

    header = make_title("Geometric Interpretation", "Connecting x = (2, 1) back to the visual")
    header.to_corner(UL, buff=0.45)

    sub = show_subtitle(scene, None, "Row Picture: (2, 1) is the exact intersection of both lines.")
    scene.play(FadeIn(header, shift=RIGHT * 0.2), run_time=1.0)

    # Left: Row Picture
    ax_row = make_grid_axes(x_range=(-1, 4, 1), y_range=(-1, 4, 1), x_length=4.8, y_length=4.2)
    ax_row.move_to(LEFT * 3.1 + DOWN * 0.2)
    l1 = ax_row.plot(lambda x: 5 - 2 * x, x_range=[0.6, 2.9], color=BLUE_PRIMARY, stroke_width=3.5)
    l2 = ax_row.plot(lambda x: 0.5 * x, x_range=[-0.8, 3.8], color=CORAL_RED, stroke_width=3.5)
    dot = Dot(ax_row.c2p(2, 1), color=EMERALD_GREEN, radius=0.1)
    lbl_row = Text("Row Picture: (2, 1)", font=FONT_MAIN, font_size=22, weight=BOLD, color=EMERALD_GREEN)
    lbl_row.next_to(ax_row, UP, buff=0.18)

    scene.play(Create(ax_row), FadeIn(lbl_row), run_time=1.3)
    scene.play(Create(l1), Create(l2), FadeIn(dot, scale=0.5), run_time=1.5)
    scene.wait(1.5)

    # Right: Column Picture
    sub = show_subtitle(scene, sub, "Column Picture: 2·a₁ + 1·a₂ lands squarely on b = (5, 0).")
    ax_col = make_grid_axes(x_range=(-1, 6, 1), y_range=(-2, 3, 1), x_length=5.2, y_length=4.2)
    ax_col.move_to(RIGHT * 3.1 + DOWN * 0.2)
    lbl_col = Text("Column Picture: 2a₁ + 1a₂ = b", font=FONT_MAIN, font_size=22, weight=BOLD, color=AMBER_GOLD)
    lbl_col.next_to(ax_col, UP, buff=0.18)

    v1 = Arrow(ax_col.c2p(0, 0), ax_col.c2p(4, 2), buff=0, color=BLUE_PRIMARY, stroke_width=4)
    v2 = Arrow(ax_col.c2p(4, 2), ax_col.c2p(5, 0), buff=0, color=AMBER_GOLD, stroke_width=4)
    vb = Arrow(ax_col.c2p(0, 0), ax_col.c2p(5, 0), buff=0, color=EMERALD_GREEN, stroke_width=4.5)

    scene.play(Create(ax_col), FadeIn(lbl_col), run_time=1.3)
    scene.play(GrowArrow(v1), GrowArrow(v2), GrowArrow(vb), run_time=1.8)
    scene.wait(3.0)

    scene.play(
        FadeOut(VGroup(header, ax_row, l1, l2, dot, lbl_row, ax_col, lbl_col, v1, v2, vb, sub)),
        run_time=1.0,
    )


class Scene5Interpretation(Scene):
    def construct(self):
        self.camera.background_color = BG_COLOR
        play_scene5(self)
