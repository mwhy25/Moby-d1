"""Full native vertical visual render for Moby Dick Shot 7.

Locked source window:
  00:01:05,240 --> 00:01:14,180
Locked cues:
  18 Ahab disagreed.
  19 He pointed at the horizon as though the ocean had personally dented his ego.
  20 The chase began.

This render intentionally contains no replacement VO or narration.
"""
from __future__ import annotations

import math
import subprocess
from pathlib import Path

import skia

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "renders" / "final"
PREVIEW_DIR = ROOT / "renders" / "previews"
OUT_DIR.mkdir(parents=True, exist_ok=True)
PREVIEW_DIR.mkdir(parents=True, exist_ok=True)
OUT_MP4 = OUT_DIR / "moby_dick_shot_0007_final_visual_v1.mp4"
OUT_SRT = OUT_DIR / "moby_dick_shot_0007_source_timeline.srt"
REL_SRT = OUT_DIR / "moby_dick_shot_0007_clip_relative.srt"
W, H, FPS = 1080, 1920, 24
SOURCE_START = 65.240
SOURCE_END = 74.180
FRAME_COUNT = math.ceil((SOURCE_END - SOURCE_START) * FPS)


def c(hex_value: str, alpha: int = 255) -> int:
    h = hex_value.lstrip("#")
    return skia.ColorSetARGB(alpha, int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def p(fill: str, alpha: int = 255, stroke: float | None = None) -> skia.Paint:
    paint = skia.Paint(Color=c(fill, alpha), AntiAlias=True)
    if stroke is not None:
        paint.setStyle(skia.Paint.kStroke_Style)
        paint.setStrokeWidth(stroke)
        paint.setStrokeJoin(skia.Paint.kRound_Join)
        paint.setStrokeCap(skia.Paint.kRound_Cap)
    return paint


def polygon(canvas: skia.Canvas, points: list[tuple[float, float]], fill: str, alpha: int = 255, outline: str | None = None, width: float = 0.0) -> None:
    path = skia.Path()
    path.moveTo(*points[0])
    for point in points[1:]:
        path.lineTo(*point)
    path.close()
    canvas.drawPath(path, p(fill, alpha))
    if outline and width:
        canvas.drawPath(path, p(outline, 240, width))


def path_fill(canvas: skia.Canvas, commands: list[tuple], fill: str, alpha: int = 255, outline: str | None = None, width: float = 0.0) -> None:
    path = skia.Path()
    for cmd in commands:
        if cmd[0] == "M":
            path.moveTo(cmd[1], cmd[2])
        elif cmd[0] == "L":
            path.lineTo(cmd[1], cmd[2])
        elif cmd[0] == "C":
            path.cubicTo(*cmd[1:])
        elif cmd[0] == "Z":
            path.close()
    canvas.drawPath(path, p(fill, alpha))
    if outline and width:
        canvas.drawPath(path, p(outline, 240, width))


def ease(v: float) -> float:
    v = max(0.0, min(1.0, v))
    return 1.0 - (1.0 - v) ** 3


def draw_world(canvas: skia.Canvas, frame: int, chase: float) -> None:
    canvas.drawRect(skia.Rect.MakeWH(W, H), p("#0A1723"))
    # Tall storm bands: a deliberate vertical maritime composition.
    for top, bottom, fill in (
        (0, 260, "#142B3A"),
        (260, 520, "#1B3948"),
        (520, 760, "#325663"),
        (760, 955, "#668181"),
        (955, 1170, "#1C4A59"),
        (1170, 1510, "#0E3245"),
        (1510, H, "#061D2C"),
    ):
        canvas.drawRect(skia.Rect.MakeLTRB(0, top, W, bottom), p(fill))

    # Heavy cloud shelves, like painted stage flats.
    for x, y, w, h, alpha in (
        (-250, 100, 760, 260, 180),
        (260, 55, 900, 300, 150),
        (650, 230, 700, 290, 155),
        (-390, 350, 950, 240, 120),
    ):
        canvas.drawOval(skia.Rect.MakeXYWH(x, y, w, h), p("#06131E", alpha))

    # Horizon slit: almost empty on purpose.
    horizon_y = 955 + math.sin(frame * 0.035) * 7
    canvas.drawRect(skia.Rect.MakeLTRB(0, horizon_y - 22, W, horizon_y + 48), p("#8BA8A7", 58))
    canvas.drawLine(0, horizon_y, W, horizon_y + math.sin(frame * 0.04) * 4, p("#D1DDD1", 75, 4))

    # Distant storm columns and rain.
    for i in range(16):
        x = (i * 91 + 32) % W
        y = (i * 79 + frame * 2) % 910
        length = 35 + (i % 4) * 20
        canvas.drawLine(x, y, x - 10, y + length, p("#B3CDD0", 24, 2.5))

    # Ocean planes.
    wave = horizon_y + 170 + math.sin(frame * 0.065) * 15
    polygon(canvas, [(0, wave), (155, wave - 60), (320, wave + 20), (505, wave - 36), (690, wave + 22), (870, wave - 66), (W, wave - 6), (W, H), (0, H)], "#061824")
    for j, fill in enumerate(("#164559", "#205C6D", "#347985")):
        pts = [(0, wave + j * 80 + 25)]
        for i in range(1, 10):
            x = i * W / 9
            y = wave + j * 80 + math.sin(i * 1.7 + frame * 0.04 + j) * (28 + j * 12)
            pts.append((x, y))
        pts += [(W, H), (0, H)]
        polygon(canvas, pts, fill, 200 - j * 25)

    # Subjective spray and forward motion after the chase begins.
    for i in range(25):
        if chase < 0.18 and i > 14:
            continue
        x = ((i * 117 + frame * (4 + i % 4)) % (W + 160)) - 80
        y = 1000 + ((i * 43 + frame * 5) % 680)
        length = 20 + (i % 5) * 12
        canvas.drawLine(x, y, x - 14, y - length, p("#D3E6DF", int(32 + chase * 115), 3.5))

    # The distant horizon target is intentionally unimpressive: a tiny pale glint.
    if chase > 0.5:
        glint = min(1.0, (chase - 0.5) * 2.0)
        gx, gy = 812, horizon_y - 10
        canvas.drawCircle(gx, gy, 7 + glint * 10, p("#E7F1E1", int(75 + glint * 100)))
        canvas.drawLine(gx - 35, gy, gx + 35, gy, p("#E7F1E1", int(35 + glint * 75), 3))


def draw_ishmael_frame(canvas: skia.Canvas, frame: int, chase: float) -> None:
    bob = math.sin(frame * 0.055) * (7 + chase * 16)
    # Wet rail and shoulder edge: camera belongs to Ishmael, not an objective drone.
    canvas.drawOval(skia.Rect.MakeXYWH(-300, 1500 + bob, 600, 620), p("#020A10", 190))
    canvas.drawOval(skia.Rect.MakeXYWH(890, 1530 - bob, 520, 590), p("#020A10", 185))
    canvas.drawLine(-140, 1645 + bob, 1150, 1510 - bob, p("#061219", 250, 54))
    canvas.drawLine(-110, 1619 + bob, 1150, 1485 - bob, p("#56747A", 95, 8))
    # Hand tightens subtly when the chase starts.
    hx, hy = 116, 1550 + bob
    canvas.drawOval(skia.Rect.MakeXYWH(hx - 38, hy - 62, 96, 138), p("#A26F58", 238))
    for i in range(4):
        canvas.drawLine(hx + i * 13, hy - 42, hx + 16 + i * 13, hy + 38, p("#69463C", 200, 6))


def draw_crew_reaction(canvas: skia.Canvas, frame: int, disagreement: float) -> None:
    # Side silhouettes remain secondary; their stillness sells the deadpan reaction.
    if disagreement <= 0:
        return
    for i, (x, y, scale) in enumerate(((132, 1065, 0.68), (236, 1120, 0.48), (325, 1085, 0.56))):
        sway = math.sin(frame * 0.03 + i) * 4
        canvas.drawOval(skia.Rect.MakeXYWH(x - 27 * scale, y - 100 * scale + sway, 54 * scale, 70 * scale), p("#07131B", int(180 * disagreement)))
        polygon(canvas, [(x - 66 * scale, y - 25 * scale), (x + 66 * scale, y - 25 * scale), (x + 55 * scale, y + 125 * scale), (x - 55 * scale, y + 125 * scale)], "#0A1A23", int(180 * disagreement))


def draw_ahab(canvas: skia.Canvas, frame: int, intro: float, pointing: float, chase: float) -> None:
    # Ahab arrives on the right through an over-serious shaft of light.
    x = 770 + math.sin(frame * 0.025) * 4
    foot_y = 1490 + math.sin(frame * 0.04) * 5 - chase * 35
    scale = 1.0 + 0.08 * intro
    canvas.save()
    canvas.translate(x, foot_y)
    canvas.scale(scale, scale)

    # Dramatic backlight, intentionally too much for the empty horizon.
    if intro > 0.05:
        canvas.drawOval(skia.Rect.MakeXYWH(-330, -1430, 600, 1550), p("#D59A5C", int(24 + intro * 55)))

    # Coat and torso.
    coat = [(-110, -520), (70, -555), (126, -70), (42, 12), (-120, -20), (-156, -360)]
    polygon(canvas, coat, "#263641", 255, "#050D13", 18)
    polygon(canvas, [(-100, -510), (-26, -540), (-8, -85), (-82, -46)], "#9A684B", 180, "#050D13", 8)

    # One natural leg and one hard graphic prosthetic leg.
    polygon(canvas, [(-55, -85), (-5, -90), (22, 290), (-24, 290)], "#344C55", 255, "#050D13", 16)
    polygon(canvas, [(32, -92), (90, -90), (165, 270), (103, 300)], "#7F6B57", 255, "#050D13", 16)
    canvas.drawRect(skia.Rect.MakeXYWH(-55, 276, 92, 32), p("#0A1116", 255))
    canvas.drawRect(skia.Rect.MakeXYWH(92, 286, 108, 34), p("#0A1116", 255))

    # Head.
    canvas.drawOval(skia.Rect.MakeXYWH(-54, -690, 112, 140), p("#A8755E", 255, 14))
    polygon(canvas, [(-72, -690), (66, -676), (46, -748), (-56, -755)], "#121D24", 255, "#050D13", 12)
    canvas.drawLine(-30, -604, 34, -594, p("#3E2523", 205, 7))
    canvas.drawCircle(30, -645, 6, p("#E0C28E", 230))

    # Pointing arm: reaches into dead empty space, the core visual joke.
    arm_start = (15, -450)
    arm_end_x = 365 + 75 * pointing
    arm_end_y = -740 + 10 * math.sin(frame * 0.05)
    canvas.drawLine(*arm_start, arm_end_x, arm_end_y, p("#31444C", 255, 54))
    canvas.drawLine(*arm_start, arm_end_x, arm_end_y, p("#050D13", 230, 72))
    canvas.drawLine(*arm_start, arm_end_x, arm_end_y, p("#31444C", 255, 48))
    canvas.drawCircle(arm_end_x, arm_end_y, 25, p("#A8755E", 255))
    # Finger extends beyond the hand toward absolutely nothing.
    canvas.drawLine(arm_end_x + 6, arm_end_y - 5, arm_end_x + 152 * pointing, arm_end_y - 16, p("#A8755E", 255, 19))
    canvas.drawLine(arm_end_x + 6, arm_end_y - 5, arm_end_x + 152 * pointing, arm_end_y - 16, p("#050D13", 210, 28))
    canvas.restore()

    # Ahab’s warm rim remains visible against the cold sky.
    if pointing > 0.2:
        canvas.drawLine(x + 150, foot_y - 746, x + 400, foot_y - 770, p("#D59A5C", int(50 + pointing * 100), 6))


def draw_motion(canvas: skia.Canvas, frame: int, chase: float) -> None:
    if chase <= 0.06:
        return
    intensity = ease(chase)
    cx, cy = 520, 1080
    for i in range(24):
        angle = -2.65 + (i / 23.0) * 5.3
        r0 = 120 + (i % 4) * 38
        r1 = r0 + 230 + intensity * 370
        canvas.drawLine(
            cx + math.cos(angle) * r0,
            cy + math.sin(angle) * r0,
            cx + math.cos(angle) * r1,
            cy + math.sin(angle) * r1,
            p("#8FB9B8", int(20 + intensity * 75), 3 + intensity * 3),
        )


def draw_caption(canvas: skia.Canvas, source_time: float) -> None:
    cue = None
    lines: list[str] = []
    if 65.240 <= source_time < 66.880:
        cue = 18
        lines = ["Ahab disagreed."]
    elif 67.140 <= source_time < 71.760:
        cue = 19
        lines = ["He pointed at the horizon as though", "the ocean had personally dented his ego."]
    elif 72.420 <= source_time < 73.620:
        cue = 20
        lines = ["The chase began."]
    if cue is None:
        return

    font = skia.Font(skia.Typeface("Arial"), 51)
    box_h = 116 if len(lines) == 1 else 178
    box_y = 1330 if len(lines) == 1 else 1276
    canvas.drawRoundRect(skia.Rect.MakeXYWH(74, box_y, 932, box_h), 22, 22, p("#02090F", 166))
    for i, line in enumerate(lines):
        canvas.drawString(line, 104, box_y + 70 + i * 62, font, p("#F7F2E5", 255))
    canvas.drawRect(skia.Rect.MakeXYWH(104, box_y + box_h - 15, 190 if cue != 19 else 430, 5), p("#D49A57", 225))


def render_frame(surface: skia.Surface, frame: int) -> None:
    source_time = SOURCE_START + frame / FPS
    local = source_time - SOURCE_START
    intro = min(1.0, local / 1.64)
    pointing = min(1.0, max(0.0, (local - 1.64) / 1.25))
    chase = min(1.0, max(0.0, (local - 7.18) / 1.20))
    canvas = surface.getCanvas()
    canvas.clear(c("#071725"))
    draw_world(canvas, frame, chase)
    draw_crew_reaction(canvas, frame, intro * (1.0 - pointing * 0.45))
    draw_ahab(canvas, frame, intro, pointing, chase)
    draw_motion(canvas, frame, chase)
    draw_ishmael_frame(canvas, frame, chase)
    draw_caption(canvas, source_time)
    # Minimal cinematic edge treatment, leaving safe caption space untouched.
    canvas.drawRect(skia.Rect.MakeLTRB(0, 0, W, 28), p("#02080D", 75))
    canvas.drawRect(skia.Rect.MakeLTRB(0, H - 30, W, H), p("#02080D", 85))


def main() -> None:
    info = skia.ImageInfo.Make(W, H, skia.kRGBA_8888_ColorType, skia.kUnpremul_AlphaType)
    surface = skia.Surface.MakeRaster(info)
    cmd = [
        "ffmpeg", "-y", "-nostats", "-loglevel", "warning",
        "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
        str(OUT_MP4),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    assert proc.stdin is not None
    stills = {0, 39, 76, 132, 172, 214}
    try:
        for frame in range(FRAME_COUNT):
            render_frame(surface, frame)
            if frame in stills:
                image = surface.makeImageSnapshot()
                data = image.encodeToData(skia.kPNG, 100)
                assert data is not None
                (PREVIEW_DIR / f"moby_dick_shot_0007_v1_f{frame:03d}.png").write_bytes(bytes(data))
            proc.stdin.write(surface.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType).tobytes())
            if (frame + 1) % 24 == 0 or frame == FRAME_COUNT - 1:
                print(f"[SHOT 0007] {frame + 1}/{FRAME_COUNT}", flush=True)
        proc.stdin.close()
        stderr = proc.stderr.read().decode("utf-8", errors="replace") if proc.stderr else ""
        rc = proc.wait()
        if rc:
            raise RuntimeError(f"FFmpeg failed ({rc}): {stderr}")
    finally:
        if proc.poll() is None:
            proc.kill()

    # Preserve the authoritative source timeline exactly.
    OUT_SRT.write_text(
        "18\n00:01:05,240 --> 00:01:06,880\nAhab disagreed.\n\n"
        "19\n00:01:07,140 --> 00:01:11,760\nHe pointed at the horizon as though the ocean had personally dented his ego.\n\n"
        "20\n00:01:12,420 --> 00:01:13,620\nThe chase began.\n",
        encoding="utf-8",
    )
    # Standalone clip-relative copy: same cue durations/text, offset only for playback of this extracted shot.
    REL_SRT.write_text(
        "18\n00:00:00,000 --> 00:00:01,640\nAhab disagreed.\n\n"
        "19\n00:00:01,900 --> 00:00:06,520\nHe pointed at the horizon as though the ocean had personally dented his ego.\n\n"
        "20\n00:00:07,180 --> 00:00:08,380\nThe chase began.\n",
        encoding="utf-8",
    )
    print(f"[FINAL VISUAL SHOT OK] {OUT_MP4}")
    print(f"[SOURCE TIMELINE] {OUT_SRT}")
    print(f"[CLIP RELATIVE] {REL_SRT}")


if __name__ == "__main__":
    main()
