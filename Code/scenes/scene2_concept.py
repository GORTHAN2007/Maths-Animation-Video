"""
Scene 2 — Concept Introduction (0:45 - 1:30, ~45 seconds)
Present the system of linear equations, animate its conversion into Ax = b,
define A, x, b clearly, and display a crisp one-sentence learning objective.
"""

from manim import *
from theme import *


def play_scene2(scene: Scene):
    # NARRATION:
    # "Let's write our two equations side by side: 2x + y = 5, and x - 2y = 0.
    #  Instead of juggling separate equations, linear algebra packs them into one compact form: Ax = b.
    #  Here, A is the coefficient matrix, x is the vector of unknowns, and b is the target vector.
    #  Our goal today is to connect this matrix equation to its geometry—
    #  so you can see why solutions exist, vanish, or multiply."

    header = make_title("From Equations to Ax = b", "Compact matrix representation")
    header.to_corner(UL, buff=0.45)

    sub = show_subtitle(scene, None, "Start with a system of two linear equations in two unknowns.")
    scene.play(FadeIn(header, shift=RIGHT * 0.2), run_time=1.0)

    # Display equations clearly
    eq1 = Text("2x  +  y  =  5", font=FONT_MAIN, font_size=36, color=TEXT_PRIMARY)
    eq2 = Text("x  -  2y =  0", font=FONT_MAIN, font_size=36, color=TEXT_PRIMARY)
    eq_group = VGroup(eq1, eq2).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(UP * 1.1)

    scene.play(Write(eq1), run_time=1.2)
    scene.play(Write(eq2), run_time=1.2)
    scene.wait(2.0)

    # Animate conversion to Ax = b
    sub = show_subtitle(scene, sub, "Pack the coefficients into matrix A, unknowns into x, and targets into b.")

    A_mat = make_matrix_2x2(
        [["2", "1"], ["1", "-2"]],
        colors=[[BLUE_PRIMARY, AMBER_GOLD], [BLUE_PRIMARY, AMBER_GOLD]],
        font_size=34,
        bracket_color=PURPLE_ACCENT,
    )
    x_vec = make_vector_2d("x", "y", c1=BLUE_PRIMARY, c2=AMBER_GOLD, font_size=34, bracket_color=TEXT_PRIMARY)
    eq_sign = Text("=", font=FONT_MAIN, font_size=36, color=TEXT_PRIMARY)
    b_vec = make_vector_2d("5", "0", c1=EMERALD_GREEN, c2=EMERALD_GREEN, font_size=34, bracket_color=EMERALD_GREEN)

    axb_group = VGroup(A_mat, x_vec, eq_sign, b_vec).arrange(RIGHT, buff=0.32).move_to(DOWN * 0.35)

    arrow = Arrow(eq_group.get_bottom() + DOWN * 0.1, axb_group.get_top() + UP * 0.1, color=TEXT_MUTED, buff=0.05)

    scene.play(GrowArrow(arrow), run_time=0.8)
    scene.play(
        FadeIn(A_mat, shift=UP * 0.2),
        FadeIn(x_vec, shift=UP * 0.2),
        FadeIn(eq_sign),
        FadeIn(b_vec, shift=UP * 0.2),
        run_time=1.8,
    )
    scene.wait(2.0)

    # Label A, x, b
    lbl_A = Text("A\nCoefficient Matrix", font=FONT_MAIN, font_size=20, color=PURPLE_ACCENT).next_to(A_mat, DOWN, buff=0.3)
    lbl_x = Text("x\nUnknowns", font=FONT_MAIN, font_size=20, color=BLUE_PRIMARY).next_to(x_vec, DOWN, buff=0.3)
    lbl_b = Text("b\nTarget Vector", font=FONT_MAIN, font_size=20, color=EMERALD_GREEN).next_to(b_vec, DOWN, buff=0.3)

    sub = show_subtitle(scene, sub, "A transforms the unknown vector x to land on the target vector b.")
    scene.play(FadeIn(lbl_A), FadeIn(lbl_x), FadeIn(lbl_b), run_time=1.4)
    scene.wait(3.0)

    # Clear top and show crisp 1-sentence learning objective
    obj_box = RoundedRectangle(
        corner_radius=0.16,
        width=11.4,
        height=1.25,
        stroke_color=BLUE_PRIMARY,
        stroke_width=2.0,
        fill_color=SUBTITLE_BG,
        fill_opacity=0.92,
    ).to_edge(DOWN, buff=1.15)
    obj_text = Text(
        "Learning Objective: Connect the algebra of Ax = b to its geometry—\n"
        "to see why linear systems have one, zero, or infinitely many solutions.",
        font=FONT_MAIN,
        font_size=22,
        color=TEXT_PRIMARY,
        line_spacing=1.25,
    ).move_to(obj_box.get_center())

    sub = show_subtitle(scene, sub, "Let's build the geometric intuition behind Ax = b.")
    scene.play(
        FadeOut(VGroup(eq_group, arrow, lbl_A, lbl_x, lbl_b)),
        axb_group.animate.move_to(UP * 0.9),
        run_time=1.2,
    )
    scene.play(FadeIn(obj_box), Write(obj_text), run_time=1.8)
    scene.wait(4.0)

    scene.play(FadeOut(VGroup(header, axb_group, obj_box, obj_text, sub)), run_time=1.0)


class Scene2Concept(Scene):
    def construct(self):
        self.camera.background_color = BG_COLOR
        play_scene2(self)
