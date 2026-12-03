# PROGRESS – Moby Dick Vertical Short (updated 2026-12-03)

Project location: `C:\Users\Kepeg\Videos\MOBY 1` (moved from `C:\Users\Kepeg\Videos\PLAN A`).

Phase: Shot 0007 visual render complete / review gate
Current version: pre-production v1 → renders/final/ (not started)

Done:
- Read and summarized the local Plan 4 skills: script-writer, director, producer, judge.
- Loaded motion-video-director workflow and applied its preflight, approval, VO lock, safe-zone, logging, preview-loop, and output requirements.
- Parsed the locked SRT: 33 cues, 121.140 seconds, 2908 frames at 24 fps.
- Created `PROJECT.md`, `plan/shot_map.md`, `plan/visual_direction.md`, `plan/caption_style.md`, `plan/audio_map.md`.
- Created `plan/asset_sheet.csv` with direct local preview links, licenses, intended use, formats, status, and skill references.
- Confirmed available local tools: Python 3.12.10, FFmpeg 9.0.2, FFprobe 9.0.2, Blender 5.3.0.

In progress:
- Shot 0007 full visual render completed and passed media validation; user review is pending.
- Waiting for user approval of Shot 0007 visual direction and asset sheet.
- Waiting for locked VO/narration master audio before any synced animatic or full build.
- Need decide whether to adapt local Plan 4 zero-external-asset pipeline for the remaining shots while keeping this native 1080x1920 / 24 fps approach.

Next step:
- After Shot 0007 visual review, explicit asset-sheet approval, and VO intake: perform the audio-muxed final pass, then continue the locked-SRT Plan 4 script/review workflow.

Open issues / user feedback not yet fixed:
- The attached SRT is present; no locked VO/narration audio is present.
- Existing local Plan 4 sample script is unrelated landscape content and cannot be reused as Moby Dick content.
- Local skill requires Plan 4 pure-code assets; user brief permits Blender/Three.js but the local skill constraint is stricter, so procedural SDF/Skia is the default unless the user approves a substitution.

Key decisions & preferences:
- Locked SRT text/timing is immutable.
- Ishmael POV is visual only; no new narration/dialogue.
- Sarcasm is visual/editorial only; no added copy.
- Native vertical 9:16, 1080x1920, 24 fps.
- No video render or scene build before locked audio arrives and asset sheet is approved.

Key files:
- `PROJECT.md`
- `plan/asset_sheet.csv`
- `plan/shot_map.md`
- `plan/visual_direction.md`
- `plan/caption_style.md`
- `plan/audio_map.md`
- `C:\Users\Kepeg\Videos\MOBY 1\moby_dick_v1_timed.srt`


Latest style preview:
- `renders/previews/moby_dick_appearance_style_v1.mp4` ? 1080x1920, 24 fps, 5.333 s, visual-only Moby Dick appearance test.
- `renders/previews/moby_dick_appearance_style_v1.srt` ? source cue 15 text/timing preserved.
