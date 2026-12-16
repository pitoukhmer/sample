# run [@handle]

Goal: today's complete package in `youtube-studio/runs/<date>/` in one pass: ideas, script, metadata, thumbnails.

## Steps

1. If a handle was given, run the `competitor` step for it first (`references/competitor.md`).
   With no handle: if the newest analysis in `youtube-studio/research/` is older than 14 days and `channel.md` lists competitors, refresh the one with the oldest analysis. Otherwise use what is on disk.
2. `ideate` (`references/ideate.md`).
3. `script` for idea 1 (`references/script.md`).
4. `metadata` (`references/metadata.md`).
5. `thumbnails` (`references/thumbnails.md`).
6. Write `runs/<date>/README.md`:

```markdown
# <date>: <title>

- Idea: #1 of 10, see ideas.md
- Script: <words> words, about <mm:ss>, see script.md
- Title: <picked title>
- Thumbnails: A `<text>`, B `<text>`, C `<text>` (<generated / prompts only>)
- Needs your eyes before publishing: <[VERIFY] items, placeholders, or "nothing">
- Next: /youtube storyboard to get scene prompts
```

Read each reference file as you reach its step. Do not skip the method to save time. If one step fails (no data, no image tool), finish the others and say plainly what was skipped.

Do not run `storyboard` as part of `run`. It is long and only useful once the user has approved the script.

## Reply

The checklist from SKILL.md, then one line: `Done: 10 ranked ideas, the #1 script, its title and description, 3 thumbnails.` adjusted to what really happened, then the folder path.

## When this runs unattended (scheduled)

- No questions. Make the reasonable choice and record it in the run README.
- Commit the new run folder and `log.md` to the current branch and push, so the result survives the session. Do not open a pull request.
- Keep the final message to two lines, for example: `Today's video is ready: "<title>". Script, metadata and 3 thumbnails in youtube-studio/runs/<date>/.` It is what the user sees as a notification.
