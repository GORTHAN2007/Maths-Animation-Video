"""
Scene 6 — Summary & Credits (4:35 - 5:05, ~30 seconds)
Recap 3 core takeaways, References, Music Credits, and AI Tool Disclosure.
"""

from manim import *
from theme import *


def play_scene6(scene: Scene):
    # NARRATION:
    # "To recap:
    #  One: Ax = b packs linear constraints into a single geometric transformation.
    #  Two: Solutions exist only when the target b lies in the span of A's columns—
    #  giving one, zero, or infinitely many solutions.
    #  Three: Gaussian elimination systematically reveals those solutions,
    #  and we can always verify them geometrically and algebraically.
    #  Thank you for watching!"

    header = make_title("Summary & Key Takeaways", "Systems of Linear Equations (Ax = b)")
    header.to_corner(UL, buff=0.45)

    scene.play(FadeIn(header, shift=RIGHT * 0.2), run_time=1.0)

    takeaways = [
        ("1. Compact Structure", "Ax = b unifies linear equations into matrix-vector form.", BLUE_PRIMARY),
        ("2. Geometric Meaning", "Solutions depend on whether b lies in the column span of A (1, 0, or ∞).", AMBER_GOLD),
        ("3. Elimination & Check", "Gaussian elimination finds x step-by-step; always verify by substitution.", EMERALD_GREEN),
    ]

    cards = []
    for title_str, desc_str, col in takeaways:
        t = Text(title_str, font=FONT_MAIN, font_size=24, weight=BOLD, color=col)
        d = Text(desc_str, font=FONT_MAIN, font_size=20, color=TEXT_PRIMARY)
        content = VGroup(t, d).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        box = RoundedRectangle(
            corner_radius=0.14,
            width=11.4,
            height=1.15,
            stroke_color=col,
            stroke_width=1.8,
            fill_color=SUBTITLE_BG,
            fill_opacity=0.85,
        )
        content.move_to(box.get_left() + RIGHT * (content.width / 2 + 0.35))
        cards.append(VGroup(box, content))

    cards_group = VGroup(*cards).arrange(DOWN, buff=0.25).move_to(UP * 0.4)

    for c in cards:
        scene.play(FadeIn(c, shift=RIGHT * 0.2), run_time=1.1)
        scene.wait(1.0)

    # Thank You footer
    thanks_box = RoundedRectangle(
        corner_radius=0.14,
        width=11.4,
        height=1.65,
        stroke_color=EMERALD_GREEN,
        stroke_width=2.0,
        fill_color=SUBTITLE_BG,
        fill_opacity=0.9,
    ).to_edge(DOWN, buff=0.45)

    thanks_text = VGroup(
        Text("Thanks for Watching!", font=FONT_MAIN, font_size=40, weight=BOLD, color=EMERALD_GREEN),
        Text("Systems of Linear Equations (Ax = b)", font=FONT_MAIN, font_size=20, color=TEXT_MUTED),
    ).arrange(DOWN, buff=0.15).move_to(thanks_box.get_center())

    scene.play(FadeIn(thanks_box), FadeIn(thanks_text), run_time=1.4)
    scene.wait(4.5)

    scene.play(FadeOut(VGroup(header, cards_group, thanks_box, thanks_text)), run_time=1.2)


class Scene6Summary(Scene):
    def construct(self):
        self.camera.background_color = BG_COLOR
        play_scene6(self)
