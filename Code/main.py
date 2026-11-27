"""
Master Manim entry point for 'Systems of Linear Equations: The Geometry of Ax = b'.
Chains Opening Frame + Scenes 1–6 into a single 1080p (16:9) video.
"""

import sys
from pathlib import Path

# Ensure Code/ is on sys.path when invoked from any working directory
CODE_DIR = Path(__file__).resolve().parent
if str(CODE_DIR) not in sys.path:
    sys.path.insert(0, str(CODE_DIR))

from manim import *
from theme import BG_COLOR
from scenes.opening_scene import play_opening
from scenes.scene1_hook import play_scene1
from scenes.scene2_concept import play_scene2
from scenes.scene3_intuition import play_scene3
from scenes.scene4_example import play_scene4
from scenes.scene5_interpretation import play_scene5
from scenes.scene6_summary import play_scene6


class LinearSystemsVideo(Scene):
    """Full ~5-minute educational animation on Systems of Linear Equations (Ax = b)."""

    def construct(self):
        self.camera.background_color = BG_COLOR
        play_opening(self)
        play_scene1(self)
        play_scene2(self)
        play_scene3(self)
        play_scene4(self)
        play_scene5(self)
        play_scene6(self)
