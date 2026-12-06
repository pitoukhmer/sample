# explainer-split

Cloned from a 35 second vertical explainer (720x1280, 30 fps). This is the editing
system only: layout, pacing, captions, motion. No footage, face, wording or logo
from the reference is reused.

## What the reference does

1. **Hook, 0 to 7s, split screen.** Bottom 56% is a plain talking head, static
   camera, no zoom. Top 35% is a textured gradient panel holding a proof graphic:
   two phone mockups side by side labelled "theirs" and "yours" with a match
   percentage that counts up between them (0 → 87 → 98).
2. **Explanation, 7 to 32s, full-screen graphics.** The face disappears, the voice
   continues. Each sentence gets one visual idea and the pieces build in on the
   spoken word: a row of cards with one highlighted, platform pills appearing one
   by one, a dark terminal typing a command, a clock card jumping forward in time,
   a timeline with a moving playhead and coloured tags, a white list of rows, a
   file folder, a swatch row, a grid of ten result cards.
3. **Call to action, 32 to 35s, split screen again.** One keyword in white letter
   tiles, a small "what you get" card below it, face back on the bottom.

## Rules

- Captions are white, heavy sans, 2 to 3 words, hard swap, no colour highlight,
  always in the same spot for a given layout. They never cover the face.
- Layout changes are hard cuts. All movement is inside the graphics.
- Something new appears on screen every 0.8 to 1.5 seconds.
- One background for the whole video: vertical gradient with fine grain.
- Small white pill labels name what you are looking at ("1 edit at a time").
- Cards have 14px radius and a soft drop shadow. Dark cards for code, white for lists.
- About 2.9 words per second spoken (100 words in 35s).

## Script skeleton (fill with your own topic)

| Beat | Seconds | Layout | Line pattern |
|---|---|---|---|
| Hook | 0-4 | split | "Someone just [new thing] that [outcome] from [tiny input]" |
| Proof | 4-7 | split | "and it's honestly [reaction] how [result]" |
| Step 1 | 7-12 | full | "You find / take [input]..." |
| Step 2 | 12-17 | full | "...do [one action] and [it runs while you do nothing]" |
| Mechanism | 17-27 | full | "What it's doing is [three verbs, one per graphic]" |
| Payoff | 27-32 | full | "Then you [add your thing] and your next [N] already [result]" |
| CTA | 32-35 | split | "Comment [WORD] below and I'll send you [thing]" |
