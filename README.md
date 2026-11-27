# M3_AnimationVideo_SystemsOfLinearEquations_\<StudentID\>

A 1080p (1920×1080, 16:9) Manim Community Edition animation teaching **Systems of Linear Equations ($Ax = b$)** in a 3Blue1Brown-inspired visual style for the Linear Algebra & Calculus (M3) Internal Assessment.

## Repository Structure

```text
.
├── Video.mp4                 # Rendered 1080p30 final animation (~5:00)
├── Storyboard.md             # 6-scene storyboard & timing breakdown
├── README.md                 # Setup, math overview, and render instructions
└── Code/
    ├── main.py               # Master Scene chaining Opening + Scenes 1–6
    ├── theme.py              # Semantic color palette, grid/matrix/subtitle helpers
    ├── render.sh             # Reproducible 1080p30 render script
    └── scenes/
        ├── opening_scene.py
        ├── scene1_hook.py
        ├── scene2_concept.py
        ├── scene3_intuition.py
        ├── scene4_example.py
        ├── scene5_interpretation.py
        └── scene6_summary.py
```

## Setup & Render Commands

### Option 1: Fast Zero-Install Renderer (Recommended — Python + Pillow + FFmpeg)
```bash
python3 Code/render_video.py
```
This renders the full `1920x1080` (30fps, ~5:05) animation directly to `Video.mp4`.

### Option 2: Manim Community Edition
1. **Install Manim Community Edition** (macOS Homebrew):
   ```bash
   brew install manim
   ```
2. **Render the full 1080p video**:
   ```bash
   chmod +x Code/render.sh
   ./Code/render.sh
   ```
   This renders `LinearSystemsVideo` at `1920x1080` (`-qh --fps 30`) and copies the output to `Video.mp4`.

3. **Preview an individual scene** (e.g., Scene 3 at 480p15):
   ```bash
   cd Code && manim -ql scenes/scene3_intuition.py Scene3Intuition
   ```

## Mathematical Verification

- **System:** $2x_1 + x_2 = 5$ and $x_1 - 2x_2 = 0$
- **Matrix Form:** $A = \begin{bmatrix} 2 & 1 \\ 1 & -2 \end{bmatrix}, \; x = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}, \; b = \begin{bmatrix} 5 \\ 0 \end{bmatrix}$
- **Solution:** $x_1 = 2, \; x_2 = 1$
- **Check:** $2(2) + 1 = 5$ and $2 - 2(1) = 0$; $2\begin{bmatrix}2\\1\end{bmatrix} + 1\begin{bmatrix}1\\-2\end{bmatrix} = \begin{bmatrix}5\\0\end{bmatrix}$.
