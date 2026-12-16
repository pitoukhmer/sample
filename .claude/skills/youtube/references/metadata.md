# metadata

Goal: `runs/<date>/metadata.md`, everything to paste into YouTube Studio for the newest `script.md`.

## Titles

Write 5, then pick one.

- Under 60 characters so it is not cut off on mobile. The strongest words first.
- Built from the title patterns in the competitor analysis (numbers, time spans, first person, bracket tags like "(Full Story)") with the user's own wording.
- The title and the thumbnail text say different things that complete each other. Never the same words twice.
- It must be true to the video. No claim the script does not deliver.
- One title aimed at search (contains the phrase people type), the rest aimed at browse (curiosity).

## Description

- First 2 lines, about 150 characters: the hook restated with the main search phrase. This is what shows before "more".
- 2 to 4 short paragraphs on what the video covers.
- Chapters taken from the script timings. First chapter at `0:00`, at least 3 chapters, each at least 10 seconds long. Mark them as estimates to adjust after editing.
- Call to action and links: write `[LINK]` placeholders, never invent URLs.
- For invented stories add a line such as "This is an original fictional story."
- If any image, voice or footage in the video is AI generated and realistic, remind the user to tick YouTube's altered content disclosure. Stylized cartoons do not need it.

## Tags and the rest

- 12 to 20 tags, most specific first, 400 characters total at most. Include the main phrase, variations, the series name and the channel name.
- 3 hashtags for the end of the description.
- A pinned comment that asks one specific question viewers can answer in a sentence.
- Category, audience setting (made for kids: almost always "no" unless the channel is for children), and suggested playlist.
- End screen suggestion: which existing or planned video to point to.

## Output: metadata.md

```markdown
# Metadata: <title>

## Title
Picked: <title> (<n> characters)

Alternatives for A/B testing:
1. ...
2. ...
3. ...
4. ...

## Description
<ready to paste block>

## Tags
<comma separated>

## Hashtags
## Pinned comment
## Settings
- Category:
- Audience:
- Playlist:
- End screen:
- Disclosure needed: yes/no, why

## Before publishing
<any [VERIFY] items carried over from the script, placeholders left to fill>
```
