"""Render one vertical style-confirmation shot for the locked Moby Dick appearance cue.

This is a visual-only preview. It does not generate or alter narration/VO.
Source cue: 15, 00:00:52,360 --> 00:00:57,660.
"""
from __future__ import annotations

import math
import subprocess
import sys
from pathlib import Path

try:
    import skia
except ModuleNotFoundError:
    print("Skia is unavailable. Run with the project's Python environment.", file=sys.stderr)
    raise

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "renders" / "previews"
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT_MP4 = OUT_DIR / "moby_dick_appearance_style_v1.mp4"
W, H, FPS = 1080, 1920, 24
FRAMES = 128  # 5.333s visual confirmation range at 24fps; source cue is 5.300s.
SOURCE_START = 52.360
SOURCE_END = 57.660

INK = skia.ColorSetARGB(255, 7, 15, 22)

def color(hex_value: str, alpha: int = 255) -> int:
    h = hex_value.lstrip("#")
    return skia.ColorSetARGB(alpha, int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def paint(fill: str, alpha: int = 255, stroke: float | None = None) -> skia.Paint:
    p = skia.Paint(Color=color(fill, alpha), AntiAlias=True)
    if stroke is not None:
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(stroke)
        p.setStrokeJoin(skia.Paint.kRound_Join)
        p.setStrokeCap(skia.Paint.kRound_Cap)
    return p


def ease_out_cubic(v: float) -> float:
    v = max(0.0, min(1.0, v))
    return 1.0 - (1.0 - v) ** 3


def polygon(canvas: skia.Canvas, points: list[tuple[float, float]], fill: str, alpha: int = 255, outline: str | None = None, width: float = 0.0) -> None:
    path = skia.Path()
    path.moveTo(*points[0])
    for point in points[1:]:
        path.lineTo(*point)
    path.close()
    canvas.drawPath(path, paint(fill, alpha))
    if outline and width:
        canvas.drawPath(path, paint(outline, 230, width))


def path_fill(canvas: skia.Canvas, commands: list[tuple], fill: str, alpha: int = 255, outline: str | None = None, width: float = 0.0) -> None:
    path = skia.Path()
    for cmd in commands:
        if cmd[0] == "M":
            path.moveTo(cmd[1], cmd[2])
        elif cmd[0] == "L":
            path.lineTo(cmd[1], cmd[2])
        elif cmd[0] == "C":
            path.cubicTo(*cmd[1:])
        elif cmd[0] == "Q":
            path.quadTo(*cmd[1:])
        elif cmd[0] == "Z":
            path.close()
    canvas.drawPath(path, paint(fill, alpha))
    if outline and width:
        canvas.drawPath(path, paint(outline, 235, width))


def draw_sky(canvas: skia.Canvas, frame: int) -> None:
    # Broad hand-painted color bands instead of a generic gradient: slate storm above,
    # deep petrol water below, with a narrow cold horizon that keeps the whale readable.
    canvas.drawRect(skia.Rect.MakeWH(W, H), paint("#0A1A27"))
    bands = [
        (0, 340, "#162B3B"),
        (340, 650, "#1F3D4B"),
        (650, 850, "#42616A"),
        (850, 1080, "#1F4657"),
        (1080, 1500, "#0E3244"),
        (1500, 1920, "#071D2D"),
    ]
    for top, bottom, fill in bands:
        canvas.drawRect(skia.Rect.MakeLTRB(0, top, W, bottom), paint(fill))

    # Storm shelves: tall vertical layers make the frame feel larger than a landscape crop.
    storm = paint("#06131E", 90)
    canvas.drawOval(skia.Rect.MakeXYWH(-180, 90, 800, 300), storm)
    canvas.drawOval(skia.Rect.MakeXYWH(350, 30, 950, 360), paint("#071522", 130))
    canvas.drawOval(skia.Rect.MakeXYWH(-360, 260, 950, 300), paint("#0C2230", 155))
    canvas.drawOval(skia.Rect.MakeXYWH(620, 250, 750, 270), paint("#102B38", 130))

    # A muted moon aperture behind the breach.
    canvas.drawCircle(550, 560, 250, paint("#A5C3BF", 30))
    canvas.drawCircle(550, 560, 166, paint("#D9E2D5", 18))

    # Painted vertical rain strokes, deterministic and sparse.
    for i in range(34):
        x = (i * 83 + 37) % W
        y = (i * 137 + frame * 3) % 1040
        length = 18 + (i % 5) * 12
        canvas.drawLine(x, y, x - 10, y + length, paint("#9CBEC0", 24, 2.0))


def draw_wave_layers(canvas: skia.Canvas, frame: int, reveal: float) -> None:
    # Dark ocean mass.
    wave_y = 1270 + math.sin(frame * 0.08) * 10
    polygon(canvas, [(0, wave_y), (180, wave_y - 55), (360, wave_y + 12), (570, wave_y - 42), (760, wave_y + 26), (930, wave_y - 64), (1080, wave_y - 2), (1080, H), (0, H)], "#061725")
    # Painterly wave planes.
    for j, (offset, fill, alpha) in enumerate(((0, "#16475A", 230), (72, "#246579", 190), (142, "#397C88", 130))):
        pts = [(0, wave_y + offset + 30)]
        for i in range(1, 10):
            x = i * W / 9
            y = wave_y + offset + math.sin(i * 1.8 + frame * 0.045 + j) * (28 + j * 9)
            pts.append((x, y))
        pts += [(W, H), (0, H)]
        polygon(canvas, pts, fill, alpha)

    # Foam planes around the breach, widening as the body clears the water.
    foam_alpha = int(85 + 150 * reveal)
    for i in range(18):
        x = 90 + ((i * 97 + frame * (2 + i % 3)) % 900)
        y = wave_y - 20 - ((i * 31) % 170) * reveal
        rx = 18 + (i % 4) * 15
        ry = 5 + (i % 3) * 4
        canvas.drawOval(skia.Rect.MakeXYWH(x - rx, y - ry, rx * 2, ry * 2), paint("#B4D7D2", foam_alpha))


def draw_boat(canvas: skia.Canvas, x: float, y: float, scale: float, lean: float = 0.0) -> None:
    canvas.save()
    canvas.translate(x, y)
    canvas.rotate(lean)
    polygon(canvas, [(-100 * scale, 0), (105 * scale, 0), (67 * scale, 34 * scale), (-56 * scale, 30 * scale)], "#07131B", 245, "#263E47", 4)
    canvas.drawLine(0, -4 * scale, 0, -210 * scale, paint("#1A2A31", 255, max(2, 5 * scale)))
    polygon(canvas, [(2 * scale, -198 * scale), (2 * scale, -34 * scale), (92 * scale, -72 * scale)], "#304951", 220)
    canvas.drawLine(-48 * scale, -38 * scale, 58 * scale, -100 * scale, paint("#C39C65", 190, max(2, 4 * scale)))
    canvas.restore()


def draw_whale(canvas: skia.Canvas, frame: int, reveal: float) -> None:
    # Whale enters nearly vertically: a slow, dignified breach, not a monster attack.
    p = ease_out_cubic(reveal)
    bob = math.sin(frame * 0.055) * 10.0
    cx = 570 + bob
    top = 1220 - p * 885
    bottom = top + 1030

    # Tail/flukes behind the body.
    polygon(canvas, [(cx - 56, bottom - 40), (cx - 250, bottom + 85), (cx - 350, bottom + 43), (cx - 235, bottom - 14), (cx - 385, bottom - 112), (cx - 180, bottom - 86), (cx, bottom - 20)], "#78979B", 255, "#091A22", 16)
    polygon(canvas, [(cx + 46, bottom - 40), (cx + 250, bottom + 85), (cx + 350, bottom + 43), (cx + 235, bottom - 14), (cx + 385, bottom - 112), (cx + 180, bottom - 86), (cx, bottom - 20)], "#78979B", 255, "#091A22", 16)

    # Main pale whale body, built as an irregular painterly path.
    body = [
        ("M", cx, top),
        ("C", cx - 190, top - 24, cx - 292, top + 105, cx - 255, top + 264),
        ("C", cx - 225, top + 405, cx - 180, top + 548, cx - 128, top + 686),
        ("C", cx - 92, top + 782, cx - 105, top + 895, cx - 36, bottom - 95),
        ("C", cx - 14, bottom - 48, cx - 4, bottom - 18, cx, bottom),
        ("C", cx + 16, bottom - 32, cx + 32, bottom - 82, cx + 64, bottom - 130),
        ("C", cx + 118, top + 890, cx + 150, top + 766, cx + 178, top + 630),
        ("C", cx + 228, top + 405, cx + 280, top + 250, cx + 245, top + 120),
        ("C", cx + 208, top + 14, cx + 116, top - 22, cx, top),
        ("Z",),
    ]
    path_fill(canvas, body, "#C7D8D2", 255, "#091A22", 18)

    # Shadow side and broad painterly planes.
    shadow = [
        ("M", cx + 22, top + 20),
        ("C", cx + 160, top + 88, cx + 190, top + 255, cx + 124, top + 445),
        ("C", cx + 88, top + 574, cx + 115, top + 774, cx + 56, bottom - 82),
        ("C", cx + 32, bottom - 130, cx + 14, bottom - 188, cx + 10, bottom - 270),
        ("C", cx + 85, top + 550, cx + 75, top + 180, cx + 22, top + 20),
        ("Z",),
    ]
    path_fill(canvas, shadow, "#8DA8AA", 210)
    highlight = [
        ("M", cx - 95, top + 55),
        ("C", cx - 185, top + 200, cx - 140, top + 390, cx - 104, top + 530),
        ("C", cx - 82, top + 610, cx - 104, top + 710, cx - 72, top + 790),
        ("C", cx - 48, top + 700, cx - 32, top + 540, cx - 52, top + 360),
        ("C", cx - 62, top + 240, cx - 30, top + 112, cx - 95, top + 55),
        ("Z",),
    ]
    path_fill(canvas, highlight, "#E8F0E5", 160)

    # Pectoral fin: a strong diagonal that reads even on a phone.
    fin = [(cx - 172, top + 480), (cx - 420, top + 700), (cx - 452, top + 782), (cx - 190, top + 620)]
    polygon(canvas, fin, "#7C989B", 245, "#091A22", 14)
    fin2 = [(cx + 158, top + 462), (cx + 355, top + 650), (cx + 376, top + 720), (cx + 178, top + 596)]
    polygon(canvas, fin2, "#91AAAB", 235, "#091A22", 12)

    # Calm eye and brow: the emotional counterpoint to the human panic.
    eye_x, eye_y = cx - 102, top + 208
    canvas.drawOval(skia.Rect.MakeXYWH(eye_x - 28, eye_y - 18, 56, 36), paint("#E9F1E4", 255))
    canvas.drawCircle(eye_x - 2, eye_y, 10, paint("#08151B"))
    canvas.drawCircle(eye_x - 5, eye_y - 4, 3, paint("#D6E7DC"))
    canvas.drawLine(eye_x - 52, eye_y - 30, eye_x + 16, eye_y - 42, paint("#6B858B", 220, 9))

    # Long scars / painterly surface marks, intentionally subtle.
    for i in range(7):
        sy = top + 315 + i * 54
        sx = cx - 55 + (i % 2) * 22
        canvas.drawLine(sx, sy, sx + 90 + (i % 3) * 22, sy + 18, paint("#718D91", 115, 6))
    for i in range(11):
        sx = cx - 195 + ((i * 71) % 330)
        sy = top + 90 + ((i * 117) % 730)
        canvas.drawLine(sx, sy, sx + 28, sy + 8, paint("#F1F5E8", 45, 4))


def draw_spray(canvas: skia.Canvas, frame: int, reveal: float) -> None:
    # Deterministic spray arcs around the breach silhouette.
    cx = 570 + math.sin(frame * 0.055) * 10
    top = 1220 - ease_out_cubic(reveal) * 885
    for i in range(42):
        angle = -2.75 + (i / 41.0) * 5.5
        radius = 300 + ((i * 47) % 260) * (0.45 + reveal)
        x = cx + math.cos(angle) * radius
        y = top + 430 + math.sin(angle) * radius * 0.42
        r = 4 + (i % 5) * 2
        alpha = int(45 + 150 * reveal)
        canvas.drawCircle(x, y, r, paint("#D4E9E0", alpha))
        if i % 4 == 0:
            canvas.drawLine(x, y, x + math.cos(angle) * 25, y - 22 - (i % 3) * 8, paint("#B4D7D2", alpha, 3))


def draw_ishmael_foreground(canvas: skia.Canvas, frame: int) -> None:
    # Subjective framing: wet rail and a partial hand anchor the viewer in Ishmael's body.
    canvas.drawOval(skia.Rect.MakeXYWH(-260, 1510, 540, 650), paint("#030A10", 175))
    canvas.drawOval(skia.Rect.MakeXYWH(870, 1510, 540, 650), paint("#030A10", 175))
    canvas.drawLine(-120, 1650, 1160, 1535 + math.sin(frame * 0.04) * 5, paint("#071118", 245, 42))
    canvas.drawLine(-100, 1627, 1160, 1514 + math.sin(frame * 0.04) * 5, paint("#527177", 95, 8))
    # One hand gripping the rail, deliberately small against the whale.
    hx, hy = 112, 1554 + math.sin(frame * 0.04) * 5
    canvas.drawOval(skia.Rect.MakeXYWH(hx - 36, hy - 60, 92, 132), paint("#A56E55", 230))
    for j in range(4):
        canvas.drawLine(hx + 10 + j * 12, hy - 38, hx + 25 + j * 12, hy + 35, paint("#6F463B", 190, 6))


def draw_subtitle(canvas: skia.Canvas, frame: int) -> None:
    # Exact locked cue text, visually wrapped only for mobile legibility.
    if frame < 0 or frame >= FRAMES:
        return
    typeface = skia.Typeface("Arial")
    font = skia.Font(typeface, 53)
    font.setEdging(skia.Font.kAntiAlias)
    line1 = "Then Moby Dick appeared:"
    line2 = "vast, pale, and magnificent."
    # Backing is a presentation aid, not added dialogue/copy.
    canvas.drawRoundRect(skia.Rect.MakeXYWH(86, 1310, 908, 174), 22, 22, paint("#02090F", 150))
    canvas.drawString(line1, 110, 1380, font, paint("#F6F1E5", 255))
    canvas.drawString(line2, 110, 1445, font, paint("#F6F1E5", 255))
    # Small warm rule echoes the ship-light accent without adding text.
    canvas.drawRect(skia.Rect.MakeXYWH(110, 1470, 210, 5), paint("#D49A57", 220))


def render_frame(surface: skia.Surface, frame: int) -> None:
    canvas = surface.getCanvas()
    canvas.clear(color("#071725"))
    reveal = max(0.0, min(1.0, frame / 114.0))
    draw_sky(canvas, frame)
    draw_wave_layers(canvas, frame, reveal)
    draw_boat(canvas, 155 + math.sin(frame * 0.04) * 12, 1325 + math.sin(frame * 0.05) * 8, 0.42, -4)
    draw_boat(canvas, 886 + math.sin(frame * 0.035) * 18, 1390 + math.sin(frame * 0.04) * 7, 0.30, 5)
    draw_spray(canvas, frame, reveal)
    draw_whale(canvas, frame, reveal)
    # Foreground spray passes over the whale edge during the final entrance.
    if reveal > 0.28:
        for i in range(11):
            x = 210 + ((i * 101 + frame * 4) % 650)
            y = 1190 - ((i * 43 + frame * 3) % 330)
            canvas.drawCircle(x, y, 4 + (i % 4) * 2, paint("#E0EFE8", 70 + int(reveal * 90)))
    draw_ishmael_foreground(canvas, frame)
    draw_subtitle(canvas, frame)
    # restrained vignette, kept away from subtitle readability
    canvas.drawRect(skia.Rect.MakeLTRB(0, 0, W, 26), paint("#02080D", 75))
    canvas.drawRect(skia.Rect.MakeLTRB(0, H - 28, W, H), paint("#02080D", 85))


def main() -> None:
    info = skia.ImageInfo.Make(W, H, skia.kRGBA_8888_ColorType, skia.kUnpremul_AlphaType)
    surface = skia.Surface.MakeRaster(info)
    cmd = [
        "ffmpeg", "-y", "-nostats", "-loglevel", "warning",
        "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
        str(OUT_MP4),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    assert proc.stdin is not None
    stills = {0, 48, 96, 127}
    try:
        for frame in range(FRAMES):
            render_frame(surface, frame)
            if frame in stills:
                image = surface.makeImageSnapshot()
                png_data = image.encodeToData(skia.kPNG, 100)
                assert png_data is not None
                (OUT_DIR / f"moby_appearance_style_v1_f{frame:03d}.png").write_bytes(bytes(png_data))
            proc.stdin.write(surface.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType).tobytes())
            if (frame + 1) % 24 == 0:
                print(f"[STYLE SHOT] {frame + 1}/{FRAMES}", flush=True)
        proc.stdin.close()
        stderr = proc.stderr.read().decode("utf-8", errors="replace") if proc.stderr else ""
        rc = proc.wait()
        if rc:
            raise RuntimeError(f"FFmpeg failed ({rc}): {stderr}")
    finally:
        if proc.poll() is None:
            proc.kill()
    sidecar = OUT_DIR / "moby_dick_appearance_style_v1.srt"
    sidecar.write_text(
        "15\n00:00:52,360 --> 00:00:57,660\nThen Moby Dick appeared: vast, pale, and magnificent.\n",
        encoding="utf-8",
    )
    print(f"[STYLE SHOT OK] {OUT_MP4}")
    print(f"[SOURCE CUE] {SOURCE_START:.3f}s–{SOURCE_END:.3f}s; subtitle sidecar preserved")


if __name__ == "__main__":
    main()
