# YouTube Studio

Workspace for the `/youtube` skill in `.claude/skills/youtube/`. Open this repository in Claude Code and type the commands below.

## First test, about 10 minutes

```
/youtube setup
/youtube competitor @somechannel
/youtube run
```

`setup` asks a few questions and fills in `channel.md`. `competitor` pulls a channel's numbers and writes what to exploit. `run` produces today's package: 10 ranked ideas, the script for the best one, title, description and tags, and 3 thumbnails.

Or skip the commands and just say: "Help me plan and script my next video".

## Commands

| Command | Result |
|---|---|
| `/youtube setup` | `channel.md` filled in |
| `/youtube competitor @handle` | `research/<handle>/report.md` (numbers) and `analysis.md` (what to do about them) |
| `/youtube ideate` | `runs/<date>/ideas.md`, 10 ranked ideas with scores |
| `/youtube script [n]` | `runs/<date>/script.md`, narration plus what is on screen, scene by scene |
| `/youtube metadata` | `runs/<date>/metadata.md`, 5 titles, description, chapters, tags, pinned comment |
| `/youtube thumbnails` | `runs/<date>/thumbnails.md`, 3 concepts A/B/C, generated through Higgsfield when connected |
| `/youtube storyboard` | `runs/<date>/storyboard.md`, one image prompt per scene with a consistent character |
| `/youtube run [@handle]` | ideate, script, metadata, thumbnails in one pass |
| `/youtube daily` | schedules `run` once a day with a notification |

## What is in this folder

- `channel.md`: your channel profile. Every command reads it. Still a blank template until you run setup.
- `research/`: one folder per analyzed channel. `research/oneyearinside/` is a real sample made while building this.
- `runs/`: one folder per day with that day's ideas, script, metadata and thumbnails.
- `log.md`: titles already used, so ideas are not repeated, and which thumbnail won each test.

## Channel data: add a YouTube API key (recommended)

The research tool works two ways.

With a YouTube Data API key it uses Google's official API: exact view counts, exact dates, tags, a deeper back catalogue. Free, and the daily quota is far more than this needs.

1. Go to console.cloud.google.com, create a project, enable "YouTube Data API v3".
2. Under Credentials, create an API key. Restrict it to the YouTube Data API.
3. Give it to Claude Code one of two ways:
   - Cloud sessions: add it to the environment as a network secret for host `www.googleapis.com`, header `X-Goog-Api-Key`. The key then never appears in the session.
   - Local: `export YOUTUBE_API_KEY=...` in your shell profile. Do not commit it.

Without a key it reads public channel pages. That needs no setup but the numbers are rounded (18K instead of 18,204), only the videos YouTube lists on the channel tab are covered, and YouTube can block it from cloud servers.

You can run the tool yourself:

```bash
python3 .claude/skills/youtube/scripts/yt_research.py channel @handle --max 60 --details 5
python3 .claude/skills/youtube/scripts/yt_research.py search "your topic" --max 20
python3 .claude/skills/youtube/scripts/test_yt_research.py   # offline tests
```

## Thumbnails and images

`/youtube thumbnails` generates 3 images through the Higgsfield connector when it is connected, and that uses Higgsfield credits. Without it you still get the three prompts. `/youtube storyboard` never generates images without asking first, because a full video is 40 to 100 of them.

## Daily run

`/youtube daily` sets it up. Two things to know first: the skill has to be on the repository's default branch for a scheduled session to find it, and each day costs one Claude session plus 3 thumbnails.

## House rules built into the skill

Ideas are original, never copies of a competitor's titles, characters or stories. Facts that cannot be checked are marked `[VERIFY]` and listed before publishing. No earnings promises. No client names without permission. Nothing about Pitou Foods states or implies Halal certification.
