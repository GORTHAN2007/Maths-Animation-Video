#!/usr/bin/env python3
"""
Fast, zero-dependency (PIL + FFmpeg) 1080p 30fps renderer for:
'Systems of Linear Equations: The Geometry of Ax = b'
Produces ./Video.mp4 (~5:00 runtime, 1920x1080, 16:9) in ~30-60 seconds.
"""

import math
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
FPS = 30

# Semantic 3Blue1Brown-inspired Palette
BG = (14, 17, 23)            # #0E1117
GRID = (51, 65, 85)          # #334155
AXIS = (100, 116, 139)       # #64748B
TEXT = (248, 250, 252)       # #F8FAFC
MUTED = (148, 163, 184)      # #94A3B8
BLUE = (56, 189, 248)        # #38BDF8
AMBER = (251, 191, 36)       # #FBBF24
CORAL = (248, 113, 113)      # #F87171
GREEN = (52, 211, 153)       # #34D399
PURPLE = (167, 139, 250)     # #A78BFA
CARD_BG = (30, 41, 59)       # #1E293B


def load_font(size: int, bold: bool = False):
    if bold:
        candidates = [
            "/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf",
            "/System/Library/Fonts/Supplemental/Times New Roman.ttf",
            "/System/Library/Fonts/Times.ttc",
        ]
    else:
        candidates = [
            "/System/Library/Fonts/Supplemental/Times New Roman.ttf",
            "/System/Library/Fonts/Times.ttc",
        ]
    for path in candidates:
        if Path(path).exists():
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    return ImageFont.load_default()


F_TITLE = load_font(64, bold=True)
F_H1 = load_font(44, bold=True)
F_H2 = load_font(34, bold=True)
F_BODY = load_font(28, bold=False)
F_SMALL = load_font(22, bold=False)
F_SUB = load_font(26, bold=False)


def ease(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return t * t * (3.0 - 2.0 * t)


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def draw_centered_text(draw: ImageDraw.ImageDraw, text: str, cx: int, cy: int, font, fill=TEXT):
    bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text((cx - tw // 2, cy - th // 2), text, font=font, fill=fill)


def draw_header(draw: ImageDraw.ImageDraw, title: str, subtitle: str):
    draw.text((70, 45), title, font=F_H1, fill=TEXT)
    draw.text((70, 100), subtitle, font=F_SMALL, fill=MUTED)


def draw_subtitle_bar(draw: ImageDraw.ImageDraw, text: str):
    if not text:
        return
    bbox = draw.textbbox((0, 0), text, font=F_SUB)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    pad_x, pad_y = 32, 16
    x0 = W // 2 - tw // 2 - pad_x
    y0 = H - 95 - th // 2 - pad_y
    x1 = W // 2 + tw // 2 + pad_x
    y1 = H - 95 + th // 2 + pad_y
    draw.rounded_rectangle([x0, y0, x1, y1], radius=16, fill=CARD_BG, outline=GRID, width=2)
    draw.text((W // 2 - tw // 2, H - 95 - th // 2), text, font=F_SUB, fill=TEXT)


def draw_grid(draw: ImageDraw.ImageDraw, ox: int, oy: int, scale: int, x_min: int, x_max: int, y_min: int, y_max: int, show_numbers: bool = True):
    for gx in range(x_min, x_max + 1):
        px = ox + gx * scale
        draw.line([(px, oy - y_max * scale), (px, oy - y_min * scale)], fill=GRID, width=1)
        if show_numbers and gx != 0:
            draw_centered_text(draw, str(gx), px, oy + 16, F_SMALL, MUTED)
    for gy in range(y_min, y_max + 1):
        py = oy - gy * scale
        draw.line([(ox + x_min * scale, py), (ox + x_max * scale, py)], fill=GRID, width=1)
        if show_numbers and gy != 0:
            draw_centered_text(draw, str(gy), ox - 18, py, F_SMALL, MUTED)
    # Axes
    draw.line([(ox + x_min * scale, oy), (ox + x_max * scale, oy)], fill=AXIS, width=3)
    draw.line([(ox, oy - y_max * scale), (ox, oy - y_min * scale)], fill=AXIS, width=3)
    if show_numbers:
        draw_centered_text(draw, "x", ox + x_max * scale + 18, oy, F_SMALL, TEXT)
        draw_centered_text(draw, "y", ox, oy - y_max * scale - 18, F_SMALL, TEXT)


def draw_arrow(draw: ImageDraw.ImageDraw, x0: float, y0: float, x1: float, y1: float, color, width: int = 5):
    draw.line([(x0, y0), (x1, y1)], fill=color, width=width)
    dx, dy = x1 - x0, y1 - y0
    length = math.hypot(dx, dy)
    if length < 1e-3:
        return
    ux, uy = dx / length, dy / length
    head = 16
    px, py = -uy, ux
    p1 = (x1 - ux * head + px * 7, y1 - uy * head + py * 7)
    p2 = (x1 - ux * head - px * 7, y1 - uy * head - py * 7)
    draw.polygon([(x1, y1), p1, p2], fill=color)


def draw_matrix_box(draw: ImageDraw.ImageDraw, cx: int, cy: int, rows, col_colors, aug: bool = False):
    """Draw a crisp 2x2 or 2x3 augmented matrix."""
    ncols = len(rows[0])
    cw = 85
    rh = 65
    total_w = ncols * cw + (30 if aug else 10)
    total_h = 2 * rh + 20
    x0 = cx - total_w // 2
    y0 = cy - total_h // 2
    x1 = cx + total_w // 2
    y1 = cy + total_h // 2

    # Brackets
    bt = 14
    draw.line([(x0 + bt, y0), (x0, y0), (x0, y1), (x0 + bt, y1)], fill=TEXT, width=3)
    draw.line([(x1 - bt, y0), (x1, y0), (x1, y1), (x1 - bt, y1)], fill=TEXT, width=3)

    for r in range(2):
        for c in range(ncols):
            ex = x0 + 45 + c * cw + (20 if aug and c == ncols - 1 else 0)
            ey = y0 + 42 + r * rh
            draw_centered_text(draw, str(rows[r][c]), ex, ey, F_H2, fill=col_colors[c])

    if aug:
        div_x = x0 + 2 * cw + 15
        draw.line([(div_x, y0 + 10), (div_x, y1 - 10)], fill=MUTED, width=2)


# ---------------------------------------------------------------------------
# Scene Renderers (return frame generator)
# ---------------------------------------------------------------------------
def emit_frames(proc, duration_sec: float, render_fn):
    total = int(duration_sec * FPS)
    for i in range(total):
        t = i / max(1, total - 1)
        img = Image.new("RGB", (W, H), BG)
        draw = ImageDraw.Draw(img)
        render_fn(draw, t, i / FPS)
        proc.stdin.write(img.tobytes())


def render_opening(proc):
    # 0:00 - 0:10 (10s)
    def frame(draw, t, sec):
        draw_grid(draw, W // 2, H // 2, 90, -10, 10, -5, 5)
        if sec > 0.5:
            draw.rounded_rectangle([W // 2 - 260, 110, W // 2 + 260, 165], radius=14, fill=CARD_BG, outline=BLUE, width=2)
            draw_centered_text(draw, "LINEAR ALGEBRA & CALCULUS (M3)", W // 2, 137, F_SMALL, BLUE)
        if sec > 1.2:
            draw_centered_text(draw, "Systems of Linear Equations", W // 2, 360, F_TITLE, TEXT)
        if sec > 2.2:
            draw_centered_text(draw, "The Geometry of Ax = b", W // 2, 445, F_H1, AMBER)
        if sec > 3.2:
            draw.rounded_rectangle([W // 2 - 360, 680, W // 2 + 360, 820], radius=16, fill=CARD_BG, outline=GRID, width=2)
            draw_centered_text(draw, "Student Name: Arju Srivastav", W // 2, 725, F_BODY, TEXT)
            draw_centered_text(draw, "Student ID: E25B070597", W // 2, 775, F_BODY, MUTED)

    emit_frames(proc, 10.0, frame)


def render_scene1(proc):
    # 0:10 - 0:45 (35s)
    def frame(draw, t, sec):
        draw_header(draw, "The Rendezvous Problem", "Two linear constraints in 2D space")
        ox, oy, sc = 1150, 560, 85
        draw_grid(draw, ox, oy, sc, -3, 6, -2, 5)

        # Path 1: 2x + y = 5 => y = 5 - 2x
        p1_prog = ease(min(1.0, sec / 4.0))
        x_a, y_a = 0.2, 4.6
        x_b, y_b = lerp(0.2, 3.3, p1_prog), 5 - 2 * lerp(0.2, 3.3, p1_prog)
        draw.line([(ox + x_a * sc, oy - y_a * sc), (ox + x_b * sc, oy - y_b * sc)], fill=BLUE, width=5)
        draw.text((70, 220), "Path 1:  2x + y = 5", font=F_BODY, fill=BLUE)

        # Path 2: x - 2y = 0 => y = 0.5*x (morphs to parallel at sec > 20)
        if sec > 3.0:
            p2_prog = ease(min(1.0, (sec - 3.0) / 4.0))
            if sec < 20.0:
                x2_a, y2_a = -1.5, -0.75
                x2_b = lerp(-1.5, 5.2, p2_prog)
                y2_b = 0.5 * x2_b
                draw.line([(ox + x2_a * sc, oy - y2_a * sc), (ox + x2_b * sc, oy - y2_b * sc)], fill=CORAL, width=5)
                draw.text((70, 275), "Path 2:  x - 2y = 0", font=F_BODY, fill=CORAL)
            else:
                # Parallel line: 2x + y = 3
                draw.line([(ox - 0.5 * sc, oy - 4.0 * sc), (ox + 2.4 * sc, oy + 1.8 * sc)], fill=AMBER, width=5)
                draw.text((70, 275), "Parallel: 2x + y = 3", font=F_BODY, fill=AMBER)

        if 9.0 < sec < 20.0:
            ix, iy = ox + 2 * sc, oy - 1 * sc
            draw.ellipse([ix - 12, iy - 12, ix + 12, iy + 12], fill=GREEN)
            draw.ellipse([ix - 24, iy - 24, ix + 24, iy + 24], outline=GREEN, width=3)
            draw.text((ix + 22, iy - 35), "Unique Rendezvous (2, 1)", font=F_SMALL, fill=GREEN)

        if sec > 21.0:
            draw.rounded_rectangle([70, 400, 620, 640], radius=16, fill=CARD_BG, outline=AMBER, width=2)
            draw.text((100, 435), "Key Question:", font=F_H2, fill=AMBER)
            draw.text((100, 490), "When does a linear system", font=F_BODY, fill=TEXT)
            draw.text((100, 530), "lock onto 1 solution, 0 solutions,", font=F_BODY, fill=TEXT)
            draw.text((100, 570), "or infinitely many solutions?", font=F_BODY, fill=TEXT)

        if sec < 9.0:
            sub = "Imagine two drones following straight-line paths in 2D space."
        elif sec < 20.0:
            sub = "Here, the paths cross at one exact point: a unique solution (2, 1)."
        else:
            sub = "But what if the paths are parallel... or the exact same line?"
        draw_subtitle_bar(draw, sub)

    emit_frames(proc, 35.0, frame)


def render_scene2(proc):
    # 0:45 - 1:30 (45s)
    def frame(draw, t, sec):
        draw_header(draw, "From Equations to Ax = b", "Compact matrix representation")

        draw_centered_text(draw, "2x  +  1y  =  5", W // 2, 220, F_H1, TEXT)
        draw_centered_text(draw, "1x  -  2y  =  0", W // 2, 285, F_H1, TEXT)

        if sec > 5.0:
            draw_arrow(draw, W // 2, 330, W // 2, 395, MUTED, width=4)
            draw_matrix_box(draw, W // 2 - 220, 490, [["2", "1"], ["1", "-2"]], [BLUE, AMBER])
            draw_matrix_box(draw, W // 2 - 40, 490, [["x"], ["y"]], [BLUE])
            draw_centered_text(draw, "=", W // 2 + 55, 490, F_H1, TEXT)
            draw_matrix_box(draw, W // 2 + 150, 490, [["5"], ["0"]], [GREEN])

        if sec > 14.0:
            draw_centered_text(draw, "A (Matrix)", W // 2 - 220, 615, F_SMALL, PURPLE)
            draw_centered_text(draw, "x (Unknowns)", W // 2 - 40, 615, F_SMALL, BLUE)
            draw_centered_text(draw, "b (Target)", W // 2 + 150, 615, F_SMALL, GREEN)

        if sec > 24.0:
            draw.rounded_rectangle([180, 700, W - 180, 845], radius=16, fill=CARD_BG, outline=BLUE, width=2)
            draw_centered_text(
                draw,
                "Learning Objective: Connect the algebra of Ax = b to its geometry—",
                W // 2, 748, F_BODY, TEXT
            )
            draw_centered_text(
                draw,
                "to see why linear systems have 1, 0, or infinitely many solutions.",
                W // 2, 798, F_BODY, AMBER
            )

        if sec < 5.0:
            sub = "Start with a system of two linear equations in two unknowns."
        elif sec < 14.0:
            sub = "Pack the coefficients into matrix A, unknowns into x, and targets into b."
        elif sec < 24.0:
            sub = "A transforms the unknown vector x to land on the target vector b."
        else:
            sub = "Let's build the geometric intuition behind Ax = b."
        draw_subtitle_bar(draw, sub)

    emit_frames(proc, 45.0, frame)


def render_scene3(proc):
    # 1:30 - 2:40 (70s)
    def frame(draw, t, sec):
        draw_header(draw, "Geometric Intuition", "Linear combinations & the 3 solution cases")

        if sec < 32.0:
            # Part A: Column Picture
            ox, oy, sc = 1150, 560, 85
            draw_grid(draw, ox, oy, sc, -1, 6, -3, 4)

            draw.text((80, 260), "Column Picture:", font=F_H2, fill=TEXT)
            draw.text((80, 320), "x [2, 1] + y [1, -2] = [5, 0]", font=F_BODY, fill=BLUE)

            # Target b = (5, 0)
            draw_arrow(draw, ox, oy, ox + 5 * sc, oy, GREEN, width=6)
            draw.text((ox + 5 * sc - 40, oy - 42), "b = (5, 0)", font=F_SMALL, fill=GREEN)

            if sec < 14.0:
                draw_arrow(draw, ox, oy, ox + 2 * sc, oy - 1 * sc, BLUE, width=5)
                draw_arrow(draw, ox, oy, ox + 1 * sc, oy + 2 * sc, AMBER, width=5)
                sub = "Column Picture: Ax = b means combining columns of A to reach b."
            else:
                p = ease(min(1.0, (sec - 14.0) / 5.0))
                tip_x = ox + lerp(2, 4, p) * sc
                tip_y = oy - lerp(1, 2, p) * sc
                draw_arrow(draw, ox, oy, tip_x, tip_y, BLUE, width=5)
                draw_arrow(draw, tip_x, tip_y, tip_x + 1 * sc, tip_y + 2 * sc, AMBER, width=5)
                sub = "Scaling a1 by 2 and adding 1*a2 tip-to-tail lands directly on b!"
        else:
            # Part B: 3 Cases side-by-side
            sub = "Every 2x2 linear system falls into one of three geometric cases."
            cards = [
                ("1. Unique Solution", GREEN, "Lines intersect at 1 point", "Columns span all of R^2"),
                ("2. No Solution", CORAL, "Parallel lines never meet", "b is off the column span"),
                ("3. Infinitely Many", AMBER, "Coincident (same) line", "Every point on line works"),
            ]
            for idx, (ct, col, d1, d2) in enumerate(cards):
                cx = 350 + idx * 610
                draw.rounded_rectangle([cx - 260, 210, cx + 260, 820], radius=18, fill=CARD_BG, outline=col, width=3)
                draw_centered_text(draw, ct, cx, 265, F_H2, col)
                # Mini axes
                mx, my, msc = cx, 500, 60
                draw_grid(draw, mx, my, msc, -2, 3, -2, 2)
                if idx == 0:
                    draw.line([(mx - 1 * msc, my - 2 * msc), (mx + 3 * msc, my + 1 * msc)], fill=BLUE, width=4)
                    draw.line([(mx - 2 * msc, my + 1.5 * msc), (mx + 3 * msc, my - 1.5 * msc)], fill=CORAL, width=4)
                    draw.ellipse([mx + 0.5 * msc - 9, my - 0.3 * msc - 9, mx + 0.5 * msc + 9, my - 0.3 * msc + 9], fill=GREEN)
                elif idx == 1:
                    draw.line([(mx - 2 * msc, my - 1.5 * msc), (mx + 3 * msc, my + 1.5 * msc)], fill=BLUE, width=4)
                    draw.line([(mx - 2 * msc, my - 0.2 * msc), (mx + 3 * msc, my + 2.8 * msc)], fill=CORAL, width=4)
                else:
                    draw.line([(mx - 2 * msc, my - 1.2 * msc), (mx + 3 * msc, my + 1.8 * msc)], fill=BLUE, width=7)
                    draw.line([(mx - 2 * msc, my - 1.2 * msc), (mx + 3 * msc, my + 1.8 * msc)], fill=AMBER, width=3)
                draw_centered_text(draw, d1, cx, 710, F_SMALL, TEXT)
                draw_centered_text(draw, d2, cx, 755, F_SMALL, MUTED)

        draw_subtitle_bar(draw, sub)

    emit_frames(proc, 70.0, frame)


def render_scene4(proc):
    # 2:40 - 3:55 (75s)
    def frame(draw, t, sec):
        draw_header(draw, "Worked Example", "Gaussian elimination & verification")

        if sec < 12.0:
            rows = [["2", "1", "5"], ["1", "-2", "0"]]
            sub = "Write the system as an augmented matrix [ A | b ]."
        elif sec < 26.0:
            rows = [["1", "-2", "0"], ["2", "1", "5"]]
            sub = "Step 1: Swap Row 1 and Row 2 for a clean pivot of 1."
        elif sec < 42.0:
            rows = [["1", "-2", "0"], ["0", "5", "5"]]
            sub = "Step 2: Subtract 2*Row 1 from Row 2 to eliminate the entry below."
        elif sec < 56.0:
            rows = [["1", "-2", "0"], ["0", "1", "1"]]
            sub = "Step 3: Divide Row 2 by 5, revealing y = 1."
        else:
            rows = [["1", "0", "2"], ["0", "1", "1"]]
            sub = "Step 4: Back-substitute (R1 + 2*R2) to isolate x = 2."

        draw_matrix_box(draw, 460, 400, rows, [BLUE, AMBER, GREEN], aug=True)

        steps = [
            (12.0, "Step 1: R1 <-> R2  (get pivot 1)", AMBER),
            (26.0, "Step 2: R2 <- R2 - 2*R1", AMBER),
            (42.0, "Step 3: R2 <- (1/5) R2   =>  y = 1", GREEN),
            (56.0, "Step 4: R1 <- R1 + 2*R2  =>  x = 2", GREEN),
        ]
        for idx, (t_start, label, col) in enumerate(steps):
            if sec >= t_start:
                draw.text((900, 260 + idx * 75), label, font=F_BODY, fill=col)

        if sec >= 60.0:
            draw.rounded_rectangle([240, 650, W - 240, 860], radius=16, fill=CARD_BG, outline=GREEN, width=3)
            draw_centered_text(draw, "Verify Solution: (x, y) = (2, 1)", W // 2, 700, F_H2, GREEN)
            draw_centered_text(draw, "Eq 1:  2(2) + 1(1) = 4 + 1 = 5   [OK]", W // 2 - 260, 780, F_BODY, TEXT)
            draw_centered_text(draw, "Eq 2:  1(2) - 2(1) = 2 - 2 = 0   [OK]", W // 2 + 260, 780, F_BODY, TEXT)
            sub = "Always verify: plugging x = 2, y = 1 back in satisfies both equations!"

        draw_subtitle_bar(draw, sub)

    emit_frames(proc, 75.0, frame)


def render_scene5(proc):
    # 3:55 - 4:35 (40s)
    def frame(draw, t, sec):
        draw_header(draw, "Geometric Interpretation", "Connecting (x, y) = (2, 1) back to the visual")

        # Left: Row Picture
        ox1, oy1, sc1 = 420, 560, 85
        draw_centered_text(draw, "Row Picture: (2, 1)", 480, 210, F_H2, GREEN)
        draw_grid(draw, ox1, oy1, sc1, -1, 4, -1, 4)
        draw.line([(ox1 + 0.6 * sc1, oy1 - 3.8 * sc1), (ox1 + 2.9 * sc1, oy1 + 0.8 * sc1)], fill=BLUE, width=5)
        draw.line([(ox1 - 0.8 * sc1, oy1 + 0.4 * sc1), (ox1 + 3.8 * sc1, oy1 - 1.9 * sc1)], fill=CORAL, width=5)
        draw.ellipse([ox1 + 2 * sc1 - 11, oy1 - 1 * sc1 - 11, ox1 + 2 * sc1 + 11, oy1 - 1 * sc1 + 11], fill=GREEN)

        # Right: Column Picture
        ox2, oy2, sc2 = 1150, 560, 85
        draw_centered_text(draw, "Column Picture: 2a1 + 1a2 = b", 1400, 210, F_H2, AMBER)
        draw_grid(draw, ox2, oy2, sc2, -1, 6, -2, 3)
        if sec > 10.0:
            draw_arrow(draw, ox2, oy2, ox2 + 4 * sc2, oy2 - 2 * sc2, BLUE, width=5)
            draw_arrow(draw, ox2 + 4 * sc2, oy2 - 2 * sc2, ox2 + 5 * sc2, oy2, AMBER, width=5)
            draw_arrow(draw, ox2, oy2, ox2 + 5 * sc2, oy2, GREEN, width=6)

        if sec < 15.0:
            sub = "Row Picture: (2, 1) is the exact intersection of both lines."
        else:
            sub = "Column Picture: 2*a1 + 1*a2 lands squarely on b = (5, 0)."
        draw_subtitle_bar(draw, sub)

    emit_frames(proc, 40.0, frame)


def render_scene6(proc):
    # 4:35 - 5:05 (30s)
    def frame(draw, t, sec):
        draw_header(draw, "Summary & Key Takeaways", "Systems of Linear Equations (Ax = b)")

        cards = [
            ("1. Compact Structure", "Ax = b unifies linear equations into matrix-vector form.", BLUE),
            ("2. Geometric Meaning", "Solutions depend on whether b lies in the column span of A (1, 0, or inf).", AMBER),
            ("3. Elimination & Check", "Gaussian elimination finds x step-by-step; always verify by substitution.", GREEN),
        ]
        for idx, (ct, cd, col) in enumerate(cards):
            if sec > idx * 3.0:
                y0 = 200 + idx * 145
                draw.rounded_rectangle([140, y0, W - 140, y0 + 115], radius=16, fill=CARD_BG, outline=col, width=2)
                draw.text((180, y0 + 20), ct, font=F_H2, fill=col)
                draw.text((180, y0 + 68), cd, font=F_BODY, fill=TEXT)

        if sec > 10.0:
            draw.rounded_rectangle([140, 690, W - 140, 910], radius=16, fill=CARD_BG, outline=GREEN, width=2)
            draw_centered_text(draw, "Thanks for Watching!", W // 2, 770, F_TITLE, GREEN)
            draw_centered_text(draw, "Systems of Linear Equations (Ax = b)", W // 2, 845, F_BODY, MUTED)

    emit_frames(proc, 30.0, frame)


def main():
    root_dir = Path(__file__).resolve().parent.parent
    out_path = root_dir / "Video.mp4"

    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo",
        "-vcodec", "rawvideo",
        "-s", f"{W}x{H}",
        "-pix_fmt", "rgb24",
        "-r", str(FPS),
        "-i", "-",
        "-an",
        "-vcodec", "libx264",
        "-pix_fmt", "yuv420p",
        "-preset", "fast",
        "-crf", "18",
        str(out_path),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    try:
        render_opening(proc)
        render_scene1(proc)
        render_scene2(proc)
        render_scene3(proc)
        render_scene4(proc)
        render_scene5(proc)
        render_scene6(proc)
    finally:
        proc.stdin.close()
        ret = proc.wait()
        if ret != 0:
            sys.exit(ret)

    print(f"Successfully rendered {out_path}")


if __name__ == "__main__":
    main()
