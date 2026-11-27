"""
Theme, semantic color palette, and reusable UI/math helpers for
'Systems of Linear Equations: The Geometry of Ax = b'.

3Blue1Brown-inspired dark slate aesthetic with semantic color coding.
"""

from manim import *

# ---------------------------------------------------------------------------
# Semantic Color Palette
# ---------------------------------------------------------------------------
BG_COLOR = "#0E1117"          # Deep dark slate/charcoal canvas
GRID_COLOR = "#334155"        # Muted slate for coordinate grid
AXIS_COLOR = "#64748B"        # Cool grey-slate for reference axes
TEXT_PRIMARY = "#F8FAFC"      # Crisp off-white for main text
TEXT_MUTED = "#94A3B8"        # Muted slate for secondary labels

BLUE_PRIMARY = "#38BDF8"      # Electric blue/cyan: primary vector, basis, x1
AMBER_GOLD = "#FBBF24"        # Warm amber-gold: secondary vector, pivot, x2
CORAL_RED = "#F87171"         # Soft coral-red: second equation, constraint
EMERALD_GREEN = "#34D399"     # Mint/emerald green: verified solution, intersection
PURPLE_ACCENT = "#A78BFA"     # Soft violet: matrix A / subspace highlight

SUBTITLE_BG = "#1E293B"       # Translucent-style dark pill for captions

# ---------------------------------------------------------------------------
# Typography & Layout Helpers
# ---------------------------------------------------------------------------
FONT_MAIN = "Helvetica Neue"
FONT_MONO = "Menlo"


def make_title(text: str, subtitle: str = None, color=TEXT_PRIMARY) -> VGroup:
    """Create a clean top-left or centered scene header."""
    title_mob = Text(text, font=FONT_MAIN, font_size=36, weight=BOLD, color=color)
    if subtitle:
        sub_mob = Text(subtitle, font=FONT_MAIN, font_size=22, color=TEXT_MUTED)
        group = VGroup(title_mob, sub_mob).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        return group
    return VGroup(title_mob)


def make_badge(label: str, color=BLUE_PRIMARY) -> VGroup:
    """Create a small pill badge for scene tags or case labels."""
    txt = Text(label, font=FONT_MAIN, font_size=20, weight=BOLD, color=color)
    box = RoundedRectangle(
        corner_radius=0.12,
        width=txt.width + 0.36,
        height=txt.height + 0.2,
        stroke_color=color,
        stroke_width=1.8,
        fill_color=BG_COLOR,
        fill_opacity=0.85,
    )
    txt.move_to(box.get_center())
    return VGroup(box, txt)


def make_subtitle(text: str) -> VGroup:
    """Create a clean, readable bottom-center subtitle/caption bar."""
    txt = Text(
        text,
        font=FONT_MAIN,
        font_size=22,
        color=TEXT_PRIMARY,
    )
    if txt.width > 12.2:
        txt.scale_to_fit_width(12.2)
    pill = RoundedRectangle(
        corner_radius=0.15,
        width=txt.width + 0.5,
        height=txt.height + 0.28,
        stroke_color=GRID_COLOR,
        stroke_width=1.2,
        fill_color=SUBTITLE_BG,
        fill_opacity=0.92,
    )
    txt.move_to(pill.get_center())
    group = VGroup(pill, txt)
    group.to_edge(DOWN, buff=0.28)
    return group


def show_subtitle(scene: Scene, current_sub: VGroup, new_text: str, run_time: float = 0.4) -> VGroup:
    """Smoothly swap the bottom subtitle bar."""
    new_sub = make_subtitle(new_text)
    if current_sub is None:
        scene.play(FadeIn(new_sub, shift=UP * 0.1), run_time=run_time)
    else:
        scene.play(
            FadeOut(current_sub, shift=DOWN * 0.08),
            FadeIn(new_sub, shift=UP * 0.08),
            run_time=run_time,
        )
    return new_sub


# ---------------------------------------------------------------------------
# Clean LaTeX-Free Matrix & Vector Builders
# ---------------------------------------------------------------------------
def make_matrix_2x2(entries, colors=None, font_size=32, bracket_color=TEXT_PRIMARY) -> VGroup:
    """
    Build a crisp 2x2 matrix mobject using Text + bracket lines.
    entries: [[a, b], [c, d]] (strings or numbers)
    colors:  [[c1, c2], [c3, c4]] optional
    """
    if colors is None:
        colors = [[TEXT_PRIMARY, TEXT_PRIMARY], [TEXT_PRIMARY, TEXT_PRIMARY]]

    e00 = Text(str(entries[0][0]), font=FONT_MAIN, font_size=font_size, color=colors[0][0])
    e01 = Text(str(entries[0][1]), font=FONT_MAIN, font_size=font_size, color=colors[0][1])
    e10 = Text(str(entries[1][0]), font=FONT_MAIN, font_size=font_size, color=colors[1][0])
    e11 = Text(str(entries[1][1]), font=FONT_MAIN, font_size=font_size, color=colors[1][1])

    col0 = VGroup(e00, e10).arrange(DOWN, buff=0.28)
    col1 = VGroup(e01, e11).arrange(DOWN, buff=0.28)
    cols = VGroup(col0, col1).arrange(RIGHT, buff=0.45)

    h = cols.height + 0.3
    w = cols.width + 0.4
    left_b = _make_bracket("[", h, bracket_color).next_to(cols, LEFT, buff=0.14)
    right_b = _make_bracket("]", h, bracket_color).next_to(cols, RIGHT, buff=0.14)
    return VGroup(left_b, cols, right_b)


def make_vector_2d(v1, v2, c1=TEXT_PRIMARY, c2=TEXT_PRIMARY, font_size=32, bracket_color=TEXT_PRIMARY) -> VGroup:
    """Build a crisp 2x1 column vector mobject."""
    t1 = Text(str(v1), font=FONT_MAIN, font_size=font_size, color=c1)
    t2 = Text(str(v2), font=FONT_MAIN, font_size=font_size, color=c2)
    col = VGroup(t1, t2).arrange(DOWN, buff=0.26)
    h = col.height + 0.28
    left_b = _make_bracket("[", h, bracket_color).next_to(col, LEFT, buff=0.12)
    right_b = _make_bracket("]", h, bracket_color).next_to(col, RIGHT, buff=0.12)
    return VGroup(left_b, col, right_b)


def make_augmented_matrix(rows, col_colors=None, font_size=30, bracket_color=TEXT_PRIMARY) -> VGroup:
    """
    Build a 2x3 augmented matrix [ a b | c ; d e | f ] with a vertical divider.
    rows: [[a, b, c], [d, e, f]]
    """
    if col_colors is None:
        col_colors = [BLUE_PRIMARY, AMBER_GOLD, EMERALD_GREEN]

    c0 = VGroup(
        Text(str(rows[0][0]), font=FONT_MAIN, font_size=font_size, color=col_colors[0]),
        Text(str(rows[1][0]), font=FONT_MAIN, font_size=font_size, color=col_colors[0]),
    ).arrange(DOWN, buff=0.3)

    c1 = VGroup(
        Text(str(rows[0][1]), font=FONT_MAIN, font_size=font_size, color=col_colors[1]),
        Text(str(rows[1][1]), font=FONT_MAIN, font_size=font_size, color=col_colors[1]),
    ).arrange(DOWN, buff=0.3)

    c2 = VGroup(
        Text(str(rows[0][2]), font=FONT_MAIN, font_size=font_size, color=col_colors[2]),
        Text(str(rows[1][2]), font=FONT_MAIN, font_size=font_size, color=col_colors[2]),
    ).arrange(DOWN, buff=0.3)

    left_block = VGroup(c0, c1).arrange(RIGHT, buff=0.45)
    divider = Line(
        UP * (left_block.height / 2 + 0.1),
        DOWN * (left_block.height / 2 + 0.1),
        color=TEXT_MUTED,
        stroke_width=2.0,
    )
    body = VGroup(left_block, divider, c2).arrange(RIGHT, buff=0.28)

    h = body.height + 0.25
    lb = _make_bracket("[", h, bracket_color).next_to(body, LEFT, buff=0.14)
    rb = _make_bracket("]", h, bracket_color).next_to(body, RIGHT, buff=0.14)
    return VGroup(lb, body, rb)


def _make_bracket(side: str, height: float, color) -> VMobject:
    """Draw a clean square bracket [ or ] of a given height."""
    half_h = height / 2
    tip = 0.12
    if side == "[":
        pts = [
            RIGHT * tip + UP * half_h,
            UP * half_h,
            DOWN * half_h,
            RIGHT * tip + DOWN * half_h,
        ]
    else:
        pts = [
            LEFT * tip + UP * half_h,
            UP * half_h,
            DOWN * half_h,
            LEFT * tip + DOWN * half_h,
        ]
    mob = VMobject(color=color, stroke_width=2.6)
    mob.set_points_as_corners(pts)
    return mob


def make_grid_axes(x_range=(-4, 6, 1), y_range=(-3, 5, 1), x_length=7.5, y_length=5.5) -> NumberPlane:
    """Create a 3Blue1Brown-style dark coordinate plane."""
    plane = NumberPlane(
        x_range=x_range,
        y_range=y_range,
        x_length=x_length,
        y_length=y_length,
        background_line_style={
            "stroke_color": GRID_COLOR,
            "stroke_width": 1.2,
            "stroke_opacity": 0.65,
        },
        axis_config={
            "stroke_color": AXIS_COLOR,
            "stroke_width": 2.2,
            "include_numbers": True,
            "font_size": 18,
            "color": TEXT_MUTED,
        },
        faded_line_ratio=0,
    )
    return plane
