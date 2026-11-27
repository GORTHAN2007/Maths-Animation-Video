"""
Scene 4 — Worked Example (2:40 - 3:55, ~75 seconds)
Step-by-step Gaussian elimination on:
  2x + y = 5
  x - 2y = 0
Highlights active operations/pivots, solves x = 2, y = 1,
and verifies by plugging back into both original equations.
"""

from manim import *
from theme import *


def play_scene4(scene: Scene):
    # NARRATION:
    # "Now let's solve our system step by step using Gaussian elimination.
    #  We write the augmented matrix [2, 1 | 5 ; 1, -2 | 0].
    #  Step 1: Swap Row 1 and Row 2 so we get a clean pivot of 1 in the top-left.
    #  Step 2: Eliminate the 2 below the pivot by replacing Row 2 with Row 2 minus 2 times Row 1.
    #  That gives [1, -2 | 0 ; 0, 5 | 5].
    #  Step 3: Divide Row 2 by 5 to get our second pivot: x2 = 1.
    #  Step 4: Back-substitute—add 2 times Row 2 to Row 1—giving x1 = 2.
    #  Finally, we verify: 2(2) + 1 = 5, and 2 - 2(1) = 0. Both equations hold!"

    header = make_title("Worked Example", "Gaussian elimination & verification")
    header.to_corner(UL, buff=0.45)

    sub = show_subtitle(scene, None, "Write the system as an augmented matrix [ A | b ].")
    scene.play(FadeIn(header, shift=RIGHT * 0.2), run_time=1.0)

    # Initial augmented matrix
    m0 = make_augmented_matrix([["2", "1", "5"], ["1", "-2", "0"]], font_size=34)
    m0.move_to(LEFT * 3.4 + UP * 0.6)
    scene.play(FadeIn(m0, shift=UP * 0.2), run_time=1.2)
    scene.wait(1.5)

    # Step 1: R1 <-> R2
    op1 = Text("Step 1: R₁ ↔ R₂  (get pivot 1)", font=FONT_MAIN, font_size=22, color=AMBER_GOLD)
    op1.move_to(RIGHT * 2.6 + UP * 1.4)
    m1 = make_augmented_matrix([["1", "-2", "0"], ["2", "1", "5"]], font_size=34)
    m1.move_to(m0.get_center())

    sub = show_subtitle(scene, sub, "Step 1: Swap Row 1 and Row 2 for a clean pivot of 1.")
    scene.play(FadeIn(op1, shift=LEFT * 0.2), run_time=0.9)
    scene.play(Transform(m0, m1), run_time=1.3)
    scene.wait(1.5)

    # Step 2: R2 <- R2 - 2*R1
    op2 = Text("Step 2: R₂ ← R₂ - 2R₁", font=FONT_MAIN, font_size=22, color=AMBER_GOLD)
    op2.next_to(op1, DOWN, aligned_edge=LEFT, buff=0.35)
    m2 = make_augmented_matrix([["1", "-2", "0"], ["0", "5", "5"]], font_size=34)
    m2.move_to(m0.get_center())

    sub = show_subtitle(scene, sub, "Step 2: Subtract 2×Row 1 from Row 2 to eliminate the entry below the pivot.")
    scene.play(FadeIn(op2, shift=LEFT * 0.2), run_time=0.9)
    scene.play(Transform(m0, m2), run_time=1.4)
    scene.wait(1.8)

    # Step 3: R2 <- (1/5) R2
    op3 = Text("Step 3: R₂ ← (1/5) R₂  ⇒  y = 1", font=FONT_MAIN, font_size=22, color=EMERALD_GREEN)
    op3.next_to(op2, DOWN, aligned_edge=LEFT, buff=0.35)
    m3 = make_augmented_matrix([["1", "-2", "0"], ["0", "1", "1"]], font_size=34)
    m3.move_to(m0.get_center())

    sub = show_subtitle(scene, sub, "Step 3: Divide Row 2 by 5, revealing y = 1.")
    scene.play(FadeIn(op3, shift=LEFT * 0.2), run_time=0.9)
    scene.play(Transform(m0, m3), run_time=1.3)
    scene.wait(1.8)

    # Step 4: R1 <- R1 + 2*R2
    op4 = Text("Step 4: R₁ ← R₁ + 2R₂  ⇒  x = 2", font=FONT_MAIN, font_size=22, color=EMERALD_GREEN)
    op4.next_to(op3, DOWN, aligned_edge=LEFT, buff=0.35)
    m4 = make_augmented_matrix([["1", "0", "2"], ["0", "1", "1"]], font_size=34)
    m4.move_to(m0.get_center())

    sub = show_subtitle(scene, sub, "Step 4: Back-substitute (R₁ + 2R₂) to isolate x = 2.")
    scene.play(FadeIn(op4, shift=LEFT * 0.2), run_time=0.9)
    scene.play(Transform(m0, m4), run_time=1.4)
    scene.wait(2.0)

    # Verification box at bottom
    verify_box = RoundedRectangle(
        corner_radius=0.15,
        width=10.8,
        height=1.55,
        stroke_color=EMERALD_GREEN,
        stroke_width=2.0,
        fill_color=SUBTITLE_BG,
        fill_opacity=0.92,
    ).move_to(DOWN * 1.45)

    v_title = Text("Verify Solution: x = (2, 1)", font=FONT_MAIN, font_size=22, weight=BOLD, color=EMERALD_GREEN)
    v_eq1 = Text("Eq 1:  2(2) + 1(1) = 4 + 1 = 5  ✓", font=FONT_MAIN, font_size=22, color=TEXT_PRIMARY)
    v_eq2 = Text("Eq 2:  1(2) - 2(1) = 2 - 2 = 0  ✓", font=FONT_MAIN, font_size=22, color=TEXT_PRIMARY)
    v_group = VGroup(v_title, VGroup(v_eq1, v_eq2).arrange(RIGHT, buff=0.8)).arrange(DOWN, buff=0.22)
    v_group.move_to(verify_box.get_center())

    sub = show_subtitle(scene, sub, "Always verify: plugging x = 2, y = 1 back in satisfies both equations!")
    scene.play(FadeIn(verify_box), Write(v_group), run_time=1.8)
    scene.wait(3.5)

    scene.play(
        FadeOut(VGroup(header, m0, op1, op2, op3, op4, verify_box, v_group, sub)),
        run_time=1.0,
    )


class Scene4Example(Scene):
    def construct(self):
        self.camera.background_color = BG_COLOR
        play_scene4(self)
