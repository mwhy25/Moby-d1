# PROJECT — Moby Dick Vertical Short

Status: PRE-PRODUCTION / ASSET-SHEET GATE

Project location: `C:\Users\Kepeg\Videos\MOBY 1` (moved from the PLAN A workspace on 2026-12-03).

## Locked source
- SRT: `C:\Users\Kepeg\Videos\MOBY 1\moby_dick_v1_timed.srt`
- SHA-256: `2BCBFF6D213E59E275D15CF5AFE09176D097EF6D8FF8F4B60B2904129D7D0D9B`
- Runtime: `00:02:01,140` (121.140 s)
- Delivery target: 1080x1920, 24 fps, 9:16, H.264 MP4 + unchanged sidecar SRT
- SRT cues: 33; subtitle text and timestamps are authoritative and must not be changed.
- Locked VO/narration audio: NOT PRESENT in the workspace at planning time. Do not substitute or generate replacement audio.

## Creative brief
A cinematic procedural 3D adaptation of *Moby Dick* told visually through Ishmael's first-person perspective. The tone is sarcastic, deadpan, and mock-serious through juxtaposition, reactions, timing, scale, and restrained editorial punctuation only. No new dialogue, narration, or replacement subtitles.

## Pipeline constraints
- The local Plan 4 skill is the controlling production pipeline: pure-code Track B using `moderngl`/GLSL SDFs, `skia-python`, `numpy`/`scipy`, and FFmpeg.
- Zero external 3D meshes, textures, downloaded WAVs, Blender scenes, neural weights, or stock plates in the final build unless the user explicitly approves a change to the local skill constraint.
- Required pre-build gates: asset sheet approval, then Plan 4 script/director/producer/judge approval, then animatic approval.
- Motion-video-director constraint also applies: no scene build or render before the final locked VO MP3 is supplied.

## Approval state
- Asset/model/template sheet: PENDING USER APPROVAL
- Locked VO/narration master: MISSING — user must provide before animatic/build
- Animatic approval: NOT STARTED
- Final render: LOCKED

## Open questions requiring user response
1. Please approve or reject `plan/asset_sheet.csv`.
2. Please provide the locked VO/narration master audio, unchanged from the SRT timing, preferably as `assets/vo/moby_dick_v1_locked.mp3` or WAV.
3. If the SRT is the only authoritative source and there is no audio, confirm that the edit should be subtitle-led with no narration audio; this would be a user-approved exception to the audio intake requirement, not a silent substitution.
4. Confirm whether final delivery should be 24 fps (recommended; matches Plan 4) rather than 30 fps.
