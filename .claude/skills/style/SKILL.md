---
name: style
description: Clone the editing style of a reference short-form video into a reusable preset, then render new videos in that style with your own script, footage and brand colours. Use when the user types /style with a video file or link, or asks to copy, match or reuse a creator's editing style.
---

# /style

Input: a local video file, or a link. Output: a folder in `presets/<name>/` and, on request, a rendered MP4.

Only the editing system is cloned: layout, pacing, caption treatment, motion, colour roles.
Never reuse the reference's footage, face, voice, wording, logo or music.

## 1. Get the reference

- Local file: use it directly.
- Link: try `yt-dlp -f mp4 -o <scratch>/ref.mp4 <url>`. If the host is blocked by the
  network policy or yt-dlp is missing, stop and ask the user to upload the file instead.
  Do not try other download routes.

## 2. Measure

    python3 .claude/skills/style/scripts/analyze.py <video> <scratch>/analysis

This writes `analysis.json` (duration, cut times, shot lengths, palette) and contact
sheets at 2 frames per second. Read every sheet. For detail, pull single frames with
`ffmpeg -ss <t> -i <video> -frames:v 1`.

## 3. Write the preset

Create `presets/<name>/` with the same five files as `presets/explainer-split/`:

- `style.md`: what the reference does beat by beat, the rules, and a script skeleton.
- `captions.json`: words per chunk, case, weight, size, position, animation.
- `transitions.json`: measured cut times, section structure, how elements enter, what is never used.
- `colors.json`: the `brand` block holds the reference colours until the user gives theirs.
- `template.html`: must expose `window.setup(data)` and `window.renderAt(seconds)`, and draw
  each frame from `seconds` alone (no CSS animations, no timers), so renders are repeatable.
  Start from the explainer-split template and change layout, type and element kinds to match.

Record only what the frames show. If something is a guess (font name, exact easing), say so in `style.md`.

## 4. Apply the brand

Ask for brand colours if they are not already known, then edit only `colors.json > brand`.

## 5. Render

Write a `<topic>.video.json` (see `presets/explainer-split/example.video.json`): scenes with a
layout and timed elements, plus caption chunks timed to the voiceover.

    node .claude/skills/style/scripts/render.mjs presets/<name> <topic>.video.json out.mp4 [--face camera.mp4]

For a real voice recording (any format, m4a preferred), give the script a `voiceLines` list
(one entry per spoken line, its caption chunks, and which scene it opens), then:

    python3 .claude/skills/style/scripts/voice_sync.py recording.m4a <topic>.video.json voice.m4a
    node .claude/skills/style/scripts/render.mjs presets/<name> <topic>.video.json out.mp4 --audio voice.m4a

voice_sync cleans the audio (trim, rumble and hiss removal, -14 LUFS), finds the pause between each
line, and retimes captions and scenes to it. If it finds too few pauses it says so: ask for a retake
with clearer pauses rather than guessing.

`--face` puts the user's camera footage and its audio into the bottom slot during split scenes.
Check the result by tiling a few frames and reading them before handing it over.
