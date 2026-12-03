# Caption Style — Locked SRT

The SRT file is authoritative. The compositor must load it as-is and preserve cue numbering, text, and timestamps. This file defines presentation only; it is not a replacement subtitle file.

- Canvas: 1080x1920, 24 fps.
- Safe zones: top 220 px, bottom 420 px, right 140 px; keep text and important faces/hands clear.
- Type: one verified, licensed heavy sans-serif; fallback to an installed system sans only for preview.
- Fill: #F7F3E8; outline/shadow: near-black #071018 with enough separation for WCAG-style high contrast.
- Layout: two lines maximum where possible; preserve cue text exactly. Wrapping is a visual layout operation, not a text edit.
- Position: center-lower default; move around face/hand action only within safe zones.
- Animation: simple opacity/settle at cue boundaries only; no word substitutions, karaoke timing, or generated copy.
- QA: compare rendered subtitle extraction against the source SRT; verify cue count, text, and timestamps byte-for-byte in the deliverable sidecar.
