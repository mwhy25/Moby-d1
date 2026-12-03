# LOG — Moby Dick Vertical Short

## 2026-12-03
- Moved the working project into `C:\Users\Kepeg\Videos\MOBY 1` from `C:\Users\Kepeg\Videos\PLAN A`. The original PLAN A workspace was left intact; no source files were deleted.
- Read local Plan 4 skill files under `.agents/skills/`: script-writer, director, producer, judge.
- Loaded motion-video-director instructions and adopted its preflight, user approval gates, no-build-before-VO rule, project tracking, preview loop, safe zones, and delivery QA.
- Inspected the repository and confirmed it is a Plan 4 Track B pure-code template with landscape examples and existing unrelated Clockwork Threshold script/reviews.
- Parsed `C:\Users\Kepeg\Videos\MOBY 1\moby_dick_v1_timed.srt`: 33 cues; runtime 121.140 s; 2908 frames at 24 fps.
- Recorded SRT SHA-256 in `PROJECT.md` and `plan/asset_sheet.csv`.
- Created pre-production planning docs and asset sheet. No video build, animation render, or replacement audio generated.
- Confirmed tools: Python 3.12.10; FFmpeg/FFprobe 9.0.2; Blender 5.3.0.
- Status: waiting for explicit user approval of the asset sheet and delivery of locked VO/narration master audio.

- User requested a single visual confirmation shot for Moby Dick appearance only.
- Created and rendered `scripts/render_moby_appearance_style.py` as a visual-only native vertical style test.
- Output: `renders/previews/moby_dick_appearance_style_v1.mp4` (1080x1920, 24 fps, 5.333 s, no audio).
- Preserved source cue as sidecar: `renders/previews/moby_dick_appearance_style_v1.srt` with cue 15 timing/text.
- Generated stills: `moby_appearance_style_v1_f000.png`, `f048.png`, `f096.png`, `f127.png`.

- User requested a full final-style render of Shot 0007 only.
- Created `scripts/render_shot_0007_final_visual.py` for the locked 00:01:05,240?00:01:14,180 window (cues 18?20).
- Render is visual-only because locked VO/narration audio is not present; no replacement audio was created.
- Output target: `renders/final/moby_dick_shot_0007_final_visual_v1.mp4`, native 1080x1920 at 24 fps, with source-timeline and clip-relative SRT sidecars.

- Shot 0007 visual render completed successfully: 215 frames, H.264 yuv420p, 1080x1920, 24 fps, 8.958 s container duration.
- Media validation passed with ffprobe. No audio was muxed because the locked VO/narration master is still absent.
