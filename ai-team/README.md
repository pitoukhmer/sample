# AI Team

A lead agent opens several idea lines at once. On each line a crew of agents running on different AI models (GPT, Qwen, Kimi, DeepSeek, with Claude as lead) talk to each other in rounds: the Strategist plans, the Researcher brings evidence, the Builder makes it testable, the Critic attacks it. After every round the lead reviews all lines and recommends keep, kill or split. You approve or override at the checkpoint, or pass `--auto` and let the lead decide. Every message goes into a Markdown log in `runs/`, so each step is traceable.

This is the workflow from the "10 lines, hourly review" math research video, adapted for business decisions.

## Setup

You need Python 3.9+ and an OpenRouter key (openrouter.ai, one key covers all the models). Load a small amount of credit first.

```bash
export OPENROUTER_API_KEY=sk-or-...
python3 ai_team.py --check            # confirms the key works and every model name exists
```

If `--check` shows MISSING, open openrouter.ai/models, find the current name, and edit `team.json`.

## Run

```bash
python3 ai_team.py "Find the best first export market for Pitou Foods chili paste"
python3 ai_team.py --lines 8 --rounds 4 --max-cost 5 "..."   # bigger search, $5 cap
python3 ai_team.py --auto "..."                              # no checkpoints
python3 ai_team.py --mock "..."                              # free dry run, fake replies
```

At each checkpoint press Enter to accept the lead's plan, type overrides such as `kill L2 keep L3 split L1`, or type `stop` to jump to the final report.

## Changing the team

Everything lives in `team.json`. Swap any `model` for another OpenRouter model (for example `google/gemini-2.5-pro`), add or remove crew members, or rewrite their prompts. `house_rules` are given to every agent; they currently block Halal claims for Pitou Foods and require flagging unconfirmed prices, unverifiable earnings and client names.

## Cost

Each round costs roughly lines × crew size model calls, plus one review call. The default of 5 lines, 4 crew and 3 rounds is about 60 to 80 calls. `--max-cost` (default $2) stops the run when spend reaches the cap. Actual prices depend on the models chosen; check openrouter.ai for current rates.
