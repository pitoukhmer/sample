# competitor @handle

Goal: turn one channel's public numbers into a short list of things the user can exploit.

## Steps

1. Normalize the handle: lowercase, no `@`, as the folder name `youtube-studio/research/<handle>/`.
2. Run the tool:
   ```bash
   python3 .claude/skills/youtube/scripts/yt_research.py channel @<handle> --max 60 --details 5 --out youtube-studio/research/<handle>
   ```
   It writes `report.md` (tables) and `channel.json` (raw). Read `report.md`.
3. For the two or three strongest topics among the outliers, check demand outside this channel:
   ```bash
   python3 .claude/skills/youtube/scripts/yt_research.py search "<topic phrase>" --max 20 --out youtube-studio/research/<handle>
   ```
   Three searches at most. With the Data API each search costs 100 of the 10,000 daily quota units.
4. Write `youtube-studio/research/<handle>/analysis.md` in the format below.
5. Add the handle to the competitors list in `channel.md` if it is not there.

## How to read the numbers

- Outlier score is views divided by the channel's median. 2x or more is a hit for that channel. One 50x video with everything else at 1x means a single breakout, so study that video, not the channel average.
- Views per day on videos under 45 days old shows what is working now. A big old video shows what worked once.
- Median views divided by subscribers above 0.3 means the audience comes back. Below 0.05 means the subscriber count was built by a few viral videos.
- Compare the outliers with the underperformers on one variable at a time: topic, title structure, length, series position (part 1 vs later parts, compilations vs episodes).
- Small samples lie. With fewer than 15 videos, say so and soften every conclusion.

## The four gaps

Work through these four lenses. Each finding needs a number or a video from the report as evidence.

1. Top videos. What do the outliers share? Name the repeatable format in one line (for example "ordinary person, sealed location, fixed time span, told in first person").
2. Keyword gaps. Topics with search demand (from the `search` runs: high median views, few recent uploads, few distinct channels) that this channel has not covered or covered badly.
3. Format gaps. What the channel does not do: lengths it avoids, full story compilations vs parts, Shorts, series, a different point of view, another language. A format that works in English and does not exist in the user's language is a gap.
4. Audience gaps. Who is watching and what they are not getting. Use titles and descriptions as evidence, plus comments if a connector can read them. Mark anything inferred as inferred.

## Output: analysis.md

```markdown
# Competitor analysis: <Channel name> (@handle)

Data from <date>, <source>. Sample: <n> videos.

## In one paragraph
<what this channel is, why it works, the single most useful lesson>

## The numbers
<5 to 7 lines: subs, median views, upload pace, typical length, best video and its outlier score>

## What works (keep)
<3 to 5 patterns, each with evidence>

## What fails (avoid)
<2 to 4 patterns, each with evidence>

## Gaps
### Top video formula
### Keyword gaps
### Format gaps
### Audience gaps

## Title and packaging patterns
<title skeletons written as fill in the blank templates, thumbnail conventions if known>

## What this means for our channel
<5 concrete moves, most valuable first>
```

Finish by telling the user the top three findings in chat and suggesting `/youtube ideate`.
