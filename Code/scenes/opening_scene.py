"""
Opening Frame (0:00 - 0:10, ~10 seconds)
Title, Concept, and Student Name / Student ID placeholders.
"""

from manim import *
from theme import *


def play_opening(scene: Scene):
    # NARRATION:
    # "Welcome. In this visual exploration, we uncover the geometry behind
    #  Systems of Linear Equations—and what Ax = b really means."

    grid = make_grid_axes(x_range=(-6, 6, 1), y_range=(-4, 4, 1), x_length=14, y_length=8)
    grid.set_opacity(0.25)

    badge = make_badge("LINEAR ALGEBRA & CALCULUS (M3)", color=BLUE_PRIMARY)
    badge.to_edge(UP, buff=0.9)

    title = Text(
        "Systems of Linear Equations",
        font=FONT_MAIN,
        font_size=54,
        weight=BOLD,
        color=TEXT_PRIMARY,
    )
    subtitle = Text(
        "The Geometry of Ax = b",
        font=FONT_MAIN,
        font_size=36,
        color=AMBER_GOLD,
    )
    title_group = VGroup(title, subtitle).arrange(DOWN, buff=0.25).move_to(UP * 0.45)

    # Decorative vectors in background
    v1 = Arrow(ORIGIN, RIGHT * 2.2 + UP * 1.1, buff=0, color=BLUE_PRIMARY, stroke_width=4).set_opacity(0.45)
    v2 = Arrow(ORIGIN, RIGHT * 1.1 + DOWN * 1.8, buff=0, color=AMBER_GOLD, stroke_width=4).set_opacity(0.45)
    v1.shift(LEFT * 4.5 + DOWN * 1.2)
    v2.shift(RIGHT * 3.8 + UP * 0.6)

    student_box = RoundedRectangle(
        corner_radius=0.15,
        width=6.8,
        height=1.15,
        stroke_color=GRID_COLOR,
        stroke_width=1.5,
        fill_color=SUBTITLE_BG,
        fill_opacity=0.85,
    ).to_edge(DOWN, buff=0.85)

    student_info = VGroup(
        Text("Student Name: Arju Srivastav", font=FONT_MAIN, font_size=22, color=TEXT_PRIMARY),
        Text("Student ID: E25B070597", font=FONT_MAIN, font_size=22, color=TEXT_MUTED),
    ).arrange(DOWN, buff=0.12).move_to(student_box.get_center())

    scene.play(FadeIn(grid), run_time=1.0)
    scene.play(
        FadeIn(badge, shift=DOWN * 0.2),
        Write(title),
        run_time=1.5,
    )
    scene.play(
        FadeIn(subtitle, shift=UP * 0.15),
        GrowArrow(v1),
        GrowArrow(v2),
        run_time=1.4,
    )
    scene.play(FadeIn(student_box), FadeIn(student_info), run_time=1.0)
    scene.wait(3.6)

    scene.play(
        FadeOut(VGroup(grid, badge, title_group, v1, v2, student_box, student_info)),
        run_time=1.2,
    )


class OpeningScene(Scene):
    def construct(self):
        self.camera.background_color = BG_COLOR
        play_opening(self)
