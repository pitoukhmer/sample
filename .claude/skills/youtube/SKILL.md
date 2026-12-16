---
name: youtube
description: YouTube channel system. Analyzes a competitor channel, finds gaps, ranks 10 video ideas, writes the script, title, description and tags, designs 3 A/B/C thumbnails and a scene storyboard, and can run the whole thing daily. Use for "/youtube ...", "plan my next video", "script my next video", "analyze this channel", "video ideas", "thumbnail ideas", or any YouTube content planning request.
argument-hint: "setup | competitor @handle | ideate | script [n] | metadata | thumbnails | storyboard | run [@handle] | daily"
---

# /youtube

One pipeline, eight commands. Each command reads the files the earlier ones wrote, so they chain, and each also works alone.

| Command | What it does | Reads | Writes |
|---|---|---|---|
| `setup` | Interviews the user and saves the channel profile | nothing | `youtube-studio/channel.md` |
| `competitor @handle` | Pulls a channel's data and finds what to exploit | channel.md | `youtube-studio/research/<handle>/` |
| `ideate` | 10 ranked video ideas | channel.md, research | `runs/<date>/ideas.md` |
| `script [n]` | Full script for idea n (default 1) | ideas.md | `runs/<date>/script.md` |
| `metadata` | Titles, description, tags, chapters, pinned comment | script.md | `runs/<date>/metadata.md` |
| `thumbnails` | 3 thumbnail concepts A/B/C, generated as images when possible | script.md, metadata.md | `runs/<date>/thumbnails.md` |
| `storyboard` | Scene by scene image prompts for the video itself | script.md | `runs/<date>/storyboard.md` |
| `run [@handle]` | ideate, script, metadata, thumbnails in one go | everything | all of the above |
| `daily` | Schedules `run` once a day | channel.md | a scheduled task |

`<date>` is today as `YYYY-MM-DD`. All paths are under `youtube-studio/` at the repository root. If a run folder for today already holds the file a command is about to write, write `-2`, `-3` and so on rather than overwrite.

## How to route

1. Take the first word of the arguments as the command. With no arguments, or a request in plain words ("help me plan and script my next video"), treat it as `run`.
2. Read the matching file in `references/` before doing the work. It holds the method and the output format. `run` reads `references/run.md`.
3. Read `youtube-studio/channel.md` first for every command except `setup`. If it is missing or still has `TODO` in the required fields, do not stop to interview unless the command is `setup`: infer what you can from the request and the competitor research, state the assumptions at the top of the output, and suggest `/youtube setup` at the end.
4. After writing files, reply with a short summary and the file paths. Show progress as a checklist of the steps you ran, like this:

```
✓ /youtube ideate
✓ /youtube script
✓ /youtube metadata
Done: 10 ranked ideas, the #1 script, its title and description.
```

## Research tool

`scripts/yt_research.py` (Python 3, no dependencies) is the only data source for channel numbers. Never invent view counts, subscriber counts or upload dates. If the tool fails, say so and continue from what is on disk, marking the output as "no fresh data".

```bash
python3 .claude/skills/youtube/scripts/yt_research.py channel @handle --max 60 --details 5 --out youtube-studio/research/<handle>
python3 .claude/skills/youtube/scripts/yt_research.py search "topic phrase" --max 20 --out youtube-studio/research/<handle>
python3 .claude/skills/youtube/scripts/yt_research.py video <id or url>
```

Data source, in order of preference:

1. YouTube Data API (exact numbers). Used automatically when `YOUTUBE_API_KEY` is set. In a cloud session the key may instead be saved on the environment as a network secret, invisible to you, so when the variable is unset try the command once with `--source api`.
2. Public channel pages (rounded numbers, can be blocked on some networks). If the API attempt fails with a 4xx error, rerun with `--source web`.

Say in the output which source the numbers came from. Setup for the key is in `youtube-studio/README.md`. If a YouTube connector (for example Composio's YouTube tools) is connected in the session, that is an acceptable substitute for the same data.

## Rules that apply to every command

- Originality. Competitor research is for patterns: formats, hooks, pacing, packaging. Never reuse a competitor's title word for word, their characters, their story, their thumbnail art or their channel name. Every idea must be the user's own angle.
- No invented facts. Statistics, prices, quotes, study results and income figures in a script need a source the user can check. If one cannot be verified, write `[VERIFY: ...]` inline and list every such marker at the end of the file.
- No earnings promises, in scripts, titles, thumbnails or descriptions. "How I made $X" style claims only when the user has supplied the number and can prove it.
- No real client or person names unless the user supplied them and said they have permission.
- Pitou Foods content: never state or imply Halal certification, in any wording or imagery.
- Language and voice come from `channel.md`. If the channel language is Khmer, write the script and metadata in Khmer and keep the image prompts in English.
- Spending. Image generation costs the user credits. Before generating, state how many images you are about to make. In an unattended daily run, generate at most the 3 thumbnails and nothing else.
