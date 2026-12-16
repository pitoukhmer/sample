# storyboard

Goal: `runs/<date>/storyboard.md`, one image prompt per scene of the newest `script.md`, so the video can be produced in an image or video generator with a consistent look.

## Steps

1. Read the script table. One storyboard row per script row. Merge rows that share the exact same picture and mark the merged time range.
2. Write the style block once, from `channel.md` (for example: "flat 2D stickman cartoon, thick black outlines, simple round head with dot eyes, limited muted palette, soft cinematic lighting, 16:9"). Every prompt starts with it, word for word.
3. Write the character block once, from `channel.md`. Every prompt containing the character includes it, word for word. Consistency comes from repeating these two blocks unchanged.
4. Per scene, add only what changes: shot size (wide, medium, close), pose, expression, setting, time of day, one prop. Vary shot sizes: never more than three of the same in a row.
5. Give each scene a motion note for animation: a slow push in, a pan, a blink, a prop movement. One motion per scene.
6. List the recurring locations and props at the top so they can be generated once and reused as references.

## Generating images

Do not generate storyboard images automatically. A full video is 40 to 100 images and that is a real cost. Offer it, with the count, and wait for a yes. When the user agrees:

- Generate the character sheet and the 3 to 5 key locations first, and use them as references for every scene.
- Work in batches of up to 12 and show the first batch before continuing.
- For stickman explainers, Higgsfield has a stickman cartoon preset; check its preset list before writing custom prompts.

## Output: storyboard.md

```markdown
# Storyboard: <title>
<n> scenes · style: <one line>

## Style block
## Character block
## Recurring locations and props

## Scenes

| # | Time | Shot | Image prompt | Motion | Narration |
|---|---|---|---|---|---|
```
