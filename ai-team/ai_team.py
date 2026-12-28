#!/usr/bin/env python3
"""
AI Team: a lead agent runs several idea "lines" in parallel, each worked on
by a small crew of agents on different AI models (GPT, Claude, Gemini, Kimi,
DeepSeek, Qwen ...) through one OpenRouter key. After every round the lead
reviews all lines and recommends which to keep, kill or split. You approve at
the checkpoint (or pass --auto to let the lead decide). Every message is
written to a Markdown log so each step is traceable.

Standard library only. Python 3.9+.

  export OPENROUTER_API_KEY=sk-or-...
  python3 ai_team.py "Your goal here"
  python3 ai_team.py --mock "Test goal"        # no key, no cost
  python3 ai_team.py --check                   # verify key + model names
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
API_BASE = "https://openrouter.ai/api/v1"


# --------------------------------------------------------------------------- #
# Model access
# --------------------------------------------------------------------------- #
class Budget:
    def __init__(self, max_usd: float):
        self.max_usd = max_usd
        self.spent = 0.0
        self.calls = 0

    def add(self, usd: float):
        self.spent += usd or 0.0
        self.calls += 1

    def exceeded(self) -> bool:
        return self.max_usd > 0 and self.spent >= self.max_usd


class Client:
    def __init__(self, budget: Budget, mock: bool = False, timeout: int = 180):
        self.budget = budget
        self.mock = mock
        self.timeout = timeout
        self.key = os.environ.get("OPENROUTER_API_KEY", "")
        if not mock and not self.key:
            sys.exit("OPENROUTER_API_KEY is not set. Use --mock to test without a key.")

    def _request(self, path: str, payload: dict | None = None) -> dict:
        data = json.dumps(payload).encode() if payload is not None else None
        req = urllib.request.Request(
            API_BASE + path,
            data=data,
            method="POST" if data else "GET",
            headers={
                "Authorization": f"Bearer {self.key}",
                "Content-Type": "application/json",
                "X-Title": "AI Team Orchestrator",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            body = e.read().decode(errors="replace")[:500]
            raise RuntimeError(f"OpenRouter HTTP {e.code}: {body}") from None

    def models(self) -> set[str]:
        return {m["id"] for m in self._request("/models").get("data", [])}

    def chat(self, model: str, system: str, user: str, max_tokens: int = 1500) -> str:
        if self.budget.exceeded():
            raise RuntimeError(f"Budget cap ${self.budget.max_usd:.2f} reached")
        if self.mock:
            self.budget.add(0.0)
            return mock_reply(system, user)
        last_err = None
        for _ in range(3):
            try:
                out = self._request("/chat/completions", {
                    "model": model,
                    "messages": [{"role": "system", "content": system},
                                 {"role": "user", "content": user}],
                    "max_tokens": max_tokens,
                    "usage": {"include": True},
                })
                self.budget.add(float(out.get("usage", {}).get("cost") or 0.0))
                return out["choices"][0]["message"]["content"] or ""
            except (RuntimeError, urllib.error.URLError, TimeoutError, KeyError) as e:
                last_err = e
        raise RuntimeError(f"{model} failed after 3 tries: {last_err}")


# --------------------------------------------------------------------------- #
# Mock replies so the whole flow can be tested for free
# --------------------------------------------------------------------------- #
def mock_reply(system: str, user: str) -> str:
    if "PLAN_LINES" in user:
        n = int(re.search(r"exactly (\d+)", user).group(1))
        return json.dumps({"lines": [
            {"id": f"L{i+1}", "title": f"Mock idea {i+1}",
             "hypothesis": f"Approach number {i+1} could reach the goal."}
            for i in range(n)]})
    if "REVIEW_LINES" in user:
        ids = re.findall(r"^### (L[\w.]+)", user, re.M)
        decisions = []
        for i, lid in enumerate(ids):
            action = "kill" if i % 2 else ("split" if i == 0 else "keep")
            d = {"id": lid, "action": action, "score": 8 - i,
                 "reason": f"Mock reason for {action}."}
            if action == "split":
                d["children"] = [
                    {"title": f"{lid} variant A", "hypothesis": "Narrow version."},
                    {"title": f"{lid} variant B", "hypothesis": "Bolder version."}]
            decisions.append(d)
        return json.dumps({"summary": "Mock review of all lines.", "decisions": decisions})
    if "FINAL_REPORT" in user:
        return "## Recommendation\nMock final recommendation.\n\n## Why\nMock reasoning."
    role = re.search(r"You are the (\w[\w ]*?)\b on", system)
    return f"[{role.group(1) if role else 'agent'}] Mock contribution responding to the thread."


# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #
def extract_json(text: str) -> dict:
    fenced = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.S)
    raw = fenced.group(1) if fenced else text[text.find("{"): text.rfind("}") + 1]
    return json.loads(raw)


class Log:
    def __init__(self, path: Path):
        self.path = path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("", encoding="utf-8")

    def write(self, text: str, echo: bool = True):
        with self.path.open("a", encoding="utf-8") as f:
            f.write(text.rstrip() + "\n\n")
        if echo:
            print(text.rstrip() + "\n")


def load_config(path: Path) -> dict:
    cfg = json.loads(path.read_text(encoding="utf-8"))
    for key in ("lead", "crew"):
        if key not in cfg:
            sys.exit(f"Config {path} is missing '{key}'")
    return cfg


# --------------------------------------------------------------------------- #
# The orchestrator
# --------------------------------------------------------------------------- #
class Team:
    def __init__(self, cfg: dict, client: Client, log: Log, goal: str, auto: bool):
        self.cfg, self.client, self.log, self.goal, self.auto = cfg, client, log, goal, auto
        self.rules = cfg.get("house_rules", "")
        self.lines: list[dict] = []
        self.graveyard: list[dict] = []

    def system_for(self, role: dict) -> str:
        return (f"You are the {role['name']} on a small AI team working toward a goal set by a "
                f"human founder. {role['prompt']}\n\nHouse rules:\n{self.rules}\n\n"
                "Be concrete and brief (under 250 words). Talk directly to your teammates. "
                "If you are unsure of a fact, say so instead of inventing it.")

    def lead_call(self, task: str, max_tokens: int = 2500) -> str:
        lead = self.cfg["lead"]
        return self.client.chat(lead["model"], self.system_for(lead), task, max_tokens)

    # -- step 1: open lines ------------------------------------------------- #
    def open_lines(self, n: int):
        task = (f"PLAN_LINES\nGoal: {self.goal}\n\nPropose exactly {n} genuinely different "
                "approaches (lines of attack). Diversity matters more than safety: a bad idea "
                "that fails fast still teaches us something. Reply with JSON only:\n"
                '{"lines":[{"id":"L1","title":"...","hypothesis":"one or two sentences"}]}')
        data = extract_json(self.lead_call(task))
        self.lines = [{**l, "id": l.get("id") or f"L{i+1}", "thread": []}
                      for i, l in enumerate(data["lines"][:n])]
        self.log.write("## Opening lines\n" + "\n".join(
            f"- **{l['id']} {l['title']}**: {l['hypothesis']}" for l in self.lines))

    # -- step 2: one round of crew talk on a line --------------------------- #
    def work_line(self, line: dict, rnd: int) -> list[tuple[str, str]]:
        out = []
        history = "\n\n".join(f"{who}: {msg}" for who, msg in line["thread"][-8:])
        for role in self.cfg["crew"]:
            convo = history + "\n\n" + "\n\n".join(f"{w}: {m}" for w, m in out)
            task = (f"Goal: {self.goal}\nLine {line['id']}: {line['title']}\n"
                    f"Hypothesis: {line['hypothesis']}\nRound {rnd}.\n\n"
                    f"Conversation so far on this line:\n{convo.strip() or '(nothing yet)'}\n\n"
                    f"Your job this turn: {role['turn']}")
            try:
                msg = self.client.chat(role["model"], self.system_for(role), task,
                                       role.get("max_tokens", 900))
            except RuntimeError as e:
                msg = f"(no reply: {e})"
            out.append((f"{role['name']} [{role['model']}]", msg.strip()))
        return out

    # -- step 3: lead review ------------------------------------------------ #
    def review(self, rnd: int, max_lines: int) -> dict:
        blocks = []
        for l in self.lines:
            recent = "\n".join(f"{w}: {m}" for w, m in l["thread"][-len(self.cfg["crew"]):])
            blocks.append(f"### {l['id']} {l['title']}\n{l['hypothesis']}\n{recent}")
        task = (f"REVIEW_LINES\nGoal: {self.goal}\nRound {rnd} just finished. "
                f"Lines alive: {len(self.lines)}. Keep at most {max_lines} alive next round.\n\n"
                + "\n\n".join(blocks) +
                "\n\nFor each line decide keep, kill or split (split = it is promising and "
                "should branch into 2 sharper child lines). Score 1-10. Killed lines must say "
                "what we learned. Reply with JSON only:\n"
                '{"summary":"...","decisions":[{"id":"L1","action":"keep|kill|split","score":7,'
                '"reason":"...","children":[{"title":"...","hypothesis":"..."}]}]}')
        return extract_json(self.lead_call(task))

    def checkpoint(self, review: dict) -> dict:
        decisions = {d["id"]: d for d in review.get("decisions", [])}
        self.log.write("### Lead review\n" + review.get("summary", "") + "\n\n" + "\n".join(
            f"- {d['id']}: **{d['action'].upper()}** (score {d.get('score','?')}) {d.get('reason','')}"
            for d in decisions.values()))
        if self.auto:
            return decisions
        print("Checkpoint. Press Enter to accept the lead's plan, or type overrides like\n"
              "  'kill L2 keep L3 split L1'   or 'stop' to end and write the final report.")
        ans = input("> ").strip()
        if ans.lower() == "stop":
            return {"__stop__": True}
        for action, lid in re.findall(r"(keep|kill|split)\s+(L[\w.]+)", ans, re.I):
            d = decisions.setdefault(lid, {"id": lid, "reason": "founder decision"})
            d["action"] = action.lower()
            d["reason"] = (d.get("reason", "") + " [founder override]").strip()
        if ans:
            self.log.write(f"**Founder input:** {ans}")
        return decisions

    def apply(self, decisions: dict, max_lines: int):
        new = []
        for l in self.lines:
            d = decisions.get(l["id"], {"action": "keep"})
            act = d.get("action", "keep")
            if act == "kill":
                self.graveyard.append({**l, "lesson": d.get("reason", "")})
            elif act == "split" and d.get("children"):
                for j, c in enumerate(d["children"][:2]):
                    new.append({"id": f"{l['id']}.{j+1}", "title": c["title"],
                                "hypothesis": c["hypothesis"], "thread": list(l["thread"][-4:]),
                                "score": d.get("score", 0)})
            else:
                new.append({**l, "score": d.get("score", 0)})
        new.sort(key=lambda x: x.get("score", 0), reverse=True)
        for extra in new[max_lines:]:
            self.graveyard.append({**extra, "lesson": "Dropped to stay under the line cap."})
        self.lines = new[:max_lines]

    # -- step 4: final report ---------------------------------------------- #
    def final_report(self):
        alive = "\n\n".join(
            f"### {l['id']} {l['title']}\n{l['hypothesis']}\n" +
            "\n".join(f"{w}: {m}" for w, m in l["thread"][-len(self.cfg['crew']):])
            for l in self.lines)
        dead = "\n".join(f"- {l['id']} {l['title']}: {l.get('lesson','')}" for l in self.graveyard)
        task = (f"FINAL_REPORT\nGoal: {self.goal}\n\nSurviving lines:\n{alive}\n\n"
                f"Killed lines and lessons:\n{dead or '(none)'}\n\nWrite the final report in "
                "Markdown for the founder: Recommendation (lead with it), Why, What we ruled out "
                "and why, Open questions and unverified claims to check, Next 3 actions.")
        self.log.write("## Final report\n" + self.lead_call(task, 3000))

    # -- main loop ---------------------------------------------------------- #
    def run(self, n_lines: int, rounds: int, max_lines: int, workers: int):
        self.log.write(f"# AI Team session\n**Goal:** {self.goal}\n\n"
                       f"**Started:** {dt.datetime.now():%Y-%m-%d %H:%M}  \n"
                       f"**Lead:** {self.cfg['lead']['model']}  \n**Crew:** " +
                       ", ".join(f"{r['name']} ({r['model']})" for r in self.cfg["crew"]))
        self.open_lines(n_lines)
        for rnd in range(1, rounds + 1):
            if not self.lines:
                self.log.write("All lines were killed.")
                break
            self.log.write(f"## Round {rnd} ({len(self.lines)} lines)")
            with cf.ThreadPoolExecutor(max_workers=workers) as pool:
                results = list(pool.map(lambda l: self.work_line(l, rnd), self.lines))
            for line, msgs in zip(self.lines, results):
                line["thread"].extend(msgs)
                self.log.write(f"### {line['id']} {line['title']}\n" + "\n\n".join(
                    f"**{w}:** {m}" for w, m in msgs), echo=False)
                print(f"  {line['id']} done ({len(msgs)} messages)")
            if rnd == rounds:
                break
            decisions = self.checkpoint(self.review(rnd, max_lines))
            if decisions.get("__stop__"):
                break
            self.apply(decisions, max_lines)
            print(f"  Spent so far: ${self.client.budget.spent:.4f} "
                  f"over {self.client.budget.calls} calls")
        self.final_report()
        self.log.write(f"---\nTotal cost: ${self.client.budget.spent:.4f} over "
                       f"{self.client.budget.calls} model calls.")


# --------------------------------------------------------------------------- #
def main():
    p = argparse.ArgumentParser(description="Multi-model AI team with founder checkpoints.")
    p.add_argument("goal", nargs="?", help="What the team should work on")
    p.add_argument("--config", default=str(HERE / "team.json"))
    p.add_argument("--lines", type=int, default=5, help="Ideas to open at the start")
    p.add_argument("--rounds", type=int, default=3)
    p.add_argument("--max-lines", type=int, default=6, help="Cap on live lines per round")
    p.add_argument("--max-cost", type=float, default=2.0, help="Stop at this USD spend (0 = no cap)")
    p.add_argument("--workers", type=int, default=4, help="Lines worked in parallel")
    p.add_argument("--auto", action="store_true", help="Skip checkpoints; the lead decides")
    p.add_argument("--mock", action="store_true", help="Fake replies, no key, no cost")
    p.add_argument("--check", action="store_true", help="Verify key and model names, then exit")
    a = p.parse_args()

    cfg = load_config(Path(a.config))
    client = Client(Budget(a.max_cost), mock=a.mock)

    if a.check:
        try:
            info = client._request("/key").get("data", {})
            left = info.get("limit_remaining")
            print(f"Key OK. Credit remaining: {'no limit set' if left is None else f'${left:.2f}'}\n")
        except RuntimeError as e:
            sys.exit(f"Key problem: {e}")
        available = client.models()
        wanted = [cfg["lead"]] + cfg["crew"]
        bad = [r for r in wanted if r["model"] not in available]
        for r in wanted:
            print(f"{'OK     ' if r not in bad else 'MISSING'} {r['name']}: {r['model']}")
        if bad:
            sys.exit("\nFix the MISSING model names in team.json (see openrouter.ai/models).")
        print("\nAll models found.")
        return

    if not a.goal:
        p.error("give a goal, e.g. python3 ai_team.py \"Find 3 export markets for ...\"")

    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    slug = re.sub(r"[^a-z0-9]+", "-", a.goal.lower())[:40].strip("-")
    log = Log(HERE / "runs" / f"{stamp}-{slug}.md")
    try:
        Team(cfg, client, log, a.goal, a.auto).run(a.lines, a.rounds, a.max_lines, a.workers)
    except (RuntimeError, json.JSONDecodeError, KeyboardInterrupt) as e:
        log.write(f"**Stopped:** {e!r}")
    print(f"\nFull log: {log.path}")


if __name__ == "__main__":
    main()
