# daily

Goal: `/youtube run` happens once a day without the user asking, and they get a notification when the package is ready.

## Before scheduling

1. `youtube-studio/channel.md` must be filled in and list at least one competitor. If not, run `setup` first. A daily run with no profile produces generic ideas every day.
2. One successful manual `/youtube run` should exist in `youtube-studio/runs/`. If none does, do one now and show it, so the user knows what they are scheduling.
3. Ask for the time of day and time zone if `channel.md` does not have them. Default: 07:00 in the user's local time.
4. Tell the user what a daily run costs them: one Claude session per day, plus 3 generated thumbnails per day if an image tool is connected. Offer "weekdays only" and "no thumbnails" as cheaper options.

## Scheduling

In a Claude Code cloud session, create a scheduled task with the scheduling tool:

- A fresh session on every run, in this environment, with this repository.
- Recurring, at the chosen time in the user's time zone. Shift the minute a little off the hour (for example 06:52 instead of 07:00).
- Push notifications on.
- Prompt:
  `Run the /youtube skill with the command "run", unattended. Follow .claude/skills/youtube/references/run.md including the section on unattended runs. Commit and push the new run folder.`

A fresh session clones the repository's default branch. The skill and `youtube-studio/` must be on that branch or the scheduled session will not find them. Check, and if they are only on a feature branch, tell the user it needs merging first.

On a local machine, either `/loop` in an open Claude Code session for the day, or a system cron entry:

```
52 6 * * * cd /path/to/repo && claude -p "/youtube run" >> youtube-studio/daily.log 2>&1
```

## After scheduling

Record it in `channel.md` under "Daily run" (time, zone, what it generates). Tell the user how to pause or change it: ask "pause the daily YouTube run" in any session, or edit the scheduled task in the Claude app.
