# script [n]

Goal: `runs/<date>/script.md`, a script a person or a voice model can read aloud as is, with visual directions for every beat.

Use idea `n` from the newest `ideas.md` (default 1). If the user gives a topic in words instead, script that. If there is no `ideas.md`, run `ideate` first.

## Length

Take the target length from `channel.md`. Spoken pace is about 150 words per minute in English, about 130 for Khmer.

| Target | Words (English) | Scenes |
|---|---|---|
| Short, under 60s | 130 to 150 | 5 to 8 |
| 8 to 12 min | 1,200 to 1,800 | 40 to 70 |
| 20 min or more | 3,000 and up | 100 and up |

For a target of 20 minutes or more, write part 1 in full (about 1,500 words) and outline the remaining parts beat by beat, unless the user asks for all of it.

## Structure

1. Hook, first 5 to 15 seconds. Open inside the situation. State the premise and the stakes, promise a payoff the video really delivers. No greeting, no "in this video", no channel intro.
2. Setup, to about the 10 percent mark. Who, where, what they want, why they cannot simply leave or quit.
3. Escalation in 3 to 5 beats. Each beat changes something: a new problem, a rule, a discovery, a cost. End each beat on an open question so there is a reason to keep watching.
4. A re-hook roughly every 60 to 90 seconds: a line that points forward ("that was the last quiet night").
5. Climax, the hardest moment, where the opening promise is paid.
6. Ending in under 20 seconds: the resolution, one line that reframes the title, then one call to action matched to the channel goal. For a series, end on the question the next part answers.

Explainer and business videos use the same skeleton: hook with the result or the mistake, the stakes for the viewer, 3 to 5 points each with a concrete example, the payoff, the call to action.

## Writing rules

- Write for the ear. Short sentences. One idea per sentence. Concrete nouns, specific numbers, named objects.
- First person present or past tense for story channels unless `channel.md` says otherwise.
- Each scene is one visual moment, 1 to 3 sentences of narration, about 5 to 12 seconds.
- Visual directions describe what is on screen in plain words, in the channel's format (for stickman: who, pose, expression, setting, one prop). Keep the recurring character identical to the character block in `channel.md`.
- Facts follow the SKILL.md rules: mark anything unverified with `[VERIFY: ...]`.
- Fiction is labelled as fiction in the description. Do not present an invented story as a true event.

## Output: script.md

```markdown
# <Final working title>
<date> · idea #<n> · target <length> · <word count> words · about <mm:ss> at <pace> wpm

## Hook options
A. <hook>
B. <hook>
C. <hook>
Picked: <letter>, because <one line>.

## Script

| # | Time | Narration | On screen |
|---|---|---|---|
| 1 | 0:00 | <narration> | <visual direction> |
| 2 | 0:07 | ... | ... |

## Narration only
<the full narration as clean paragraphs, no table, ready to paste into a voice tool>

## Notes for production
- Music and sound: <mood per act>
- Recurring visuals: <character, key locations, props>
- To verify before publishing: <every [VERIFY] item, or "nothing">
```

After writing, append one line to `youtube-studio/log.md`: `<date> | <title> | scripted`. Create the file with a `# Idea log` heading if it does not exist.
