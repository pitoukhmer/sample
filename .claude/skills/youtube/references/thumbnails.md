# thumbnails

Goal: 3 thumbnail concepts, A, B and C, different enough that a YouTube "Test & compare" run teaches something, saved in `runs/<date>/thumbnails.md` with the images when they can be generated.

## Design the three

Each concept tests a different idea, not a different color:

- A, the situation: the character inside the premise at its calmest or strangest moment. Text is the time span or number (for example `1 YEAR`).
- B, the emotion: the peak moment of fear, shock or joy, face large. Text is one feeling or verb (for example `TRAPPED`).
- C, the story start: the first step of the journey, bright and inviting. Text marks the beginning (for example `DAY 1`).

Adapt the three angles to the niche (for an explainer: the result, the mistake, the before and after) but keep them clearly distinct.

Rules for all three:

- 16:9. Must read at phone size: one focal subject, one setting, at most 3 words of text, 2 is better.
- Text in thick bold capitals with a dark outline, placed away from the bottom right corner where the duration badge sits.
- High contrast between subject and background. Saturated colors. No small details.
- The recurring character matches the character block in `channel.md` exactly: same outfit, same colors, same proportions in A, B and C.
- Thumbnail text never repeats the title.
- No logos, brands or real people's faces unless the user supplied them. For Pitou Foods, no Halal marks or wording.

## Prompt format

Write each prompt as one paragraph in English:

`YouTube thumbnail, 16:9. <art style from channel.md>. <character block>. <pose and expression>. <setting, time of day, lighting>. <one key prop>. Bold text "<TEXT>" in <color> block capitals with thick black outline at <position>. High contrast, clean composition, readable at small size.`

## Generate

If Higgsfield image tools are available in the session (search for `generate_image_batch` with the tool search if they are not loaded):

1. Tell the user you are generating 3 images. In an interactive session, estimate the cost first with the Higgsfield cost tool and state it. If it reports the balance is too low, skip generation.
2. If `channel.md` has a character reference image id, pass it as a reference so the character stays consistent.
3. Generate A, B and C in one batch, aspect ratio 16:9, use case `ads_social`, model `auto` unless `channel.md` names one.
4. Wait for the jobs, then put the result links in `thumbnails.md`. If the session can download them, save them as `runs/<date>/thumb-a.png`, `thumb-b.png`, `thumb-c.png`.
5. If generated text is misspelled, regenerate that one once. If it fails again, note that the text should be added in an editor.

If no image tool is available, write the three prompts and say they are ready to paste into any image generator. That still completes the command.

## Output: thumbnails.md

```markdown
# Thumbnails: <title>

| | Angle | Text | Image |
|---|---|---|---|
| A | <situation> | `1 YEAR` | <link or "not generated"> |
| B | <emotion> | `TRAPPED` | ... |
| C | <story start> | `DAY 1` | ... |

## A
Prompt: ...
Why it might win: ...

## B
## C

## How to test
Upload all three in YouTube Studio under Thumbnail > Test & compare. Let it run until YouTube declares a result, then record the winner in `youtube-studio/log.md` so future thumbnails lean that way.
```
