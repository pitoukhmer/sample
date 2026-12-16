# ideate

Goal: `runs/<date>/ideas.md` with exactly 10 ideas, ranked, the first one ready to script.

## Inputs

- `youtube-studio/channel.md`
- Every `youtube-studio/research/*/analysis.md`. If the newest one is older than 14 days, or there is none and `channel.md` lists competitors, run the `competitor` step for the first listed competitor before ideating. If there are no competitors at all, ideate from the niche alone and say the ranking has no data behind it.
- `youtube-studio/log.md`: ideas already used. Never repeat one, and do not offer a near duplicate of the last 20.

## Method

1. Generate about 25 candidates from four sources: the top video formula applied to a new subject, each keyword gap, each format gap, and each audience gap.
2. Drop anything that copies a competitor's specific video, breaks a rule in SKILL.md, or cannot be produced in the channel's format.
3. Score the rest 1 to 5 on each of:
   - Demand: evidence people watch this (outlier score of the nearest competitor video, search results).
   - Gap: how badly served the topic is right now.
   - Fit: matches the channel's niche, character and audience.
   - Hook: can the first sentence and the thumbnail create curiosity without lying?
   - Effort: 5 is easy to produce in this format, 1 is very hard.
4. Total = Demand x2 + Gap x2 + Fit + Hook + Effort (max 35). Rank by total. Break ties toward the idea that can become a series.
5. Check the top 3 once more against `log.md` and the originality rule.

## Output: ideas.md

```markdown
# 10 ranked video ideas
<date> · based on <which research files, or "no competitor data">

1. <Working title>
2. <Working title>
...
10. <Working title>

## Why this order

| # | Idea | Demand | Gap | Fit | Hook | Effort | Total |
|---|---|---|---|---|---|---|---|

## The ideas

### 1. <Working title>
- Premise: <two sentences>
- Hook (first line of the video): <one sentence>
- Why it should work: <the evidence, with numbers from the research>
- Thumbnail in one line: <image idea, 3 words of text at most>
- Series potential: <none / parts / recurring format>
- Risk: <what could make it flop>

### 2. ...
```

Working titles follow the title patterns found in the research but with the user's own subject and wording. Keep them under 60 characters.

Reply in chat with the plain numbered list of 10 and one line on why number 1 won.
