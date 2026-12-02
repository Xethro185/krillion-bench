"""RESULTS.md for one day's runs: python summarise.py runs/2026-11-21"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

day = Path(sys.argv[1])
rows, per_q = [], []
runs = sorted(p for p in day.iterdir() if (p / "timing.json").exists())
verified = json.loads((day / "verified.json").read_text(encoding="utf-8"))
# Same seven prompts for every run: fill a question one run's log did not show in readable form.
questions = {}
for d in runs:
    for p in json.loads((d / "timing.json").read_text(encoding="utf-8"))["prompts"]:
        questions.setdefault(p["n"], p.get("question"))
for d in runs:
    t = json.loads((d / "timing.json").read_text(encoding="utf-8"))
    final = t["final"]
    score, better = verified[d.name]
    used = [p.get("page_time_used_s") for p in t["prompts"] if p.get("page_time_used_s") is not None]
    rows.append(f"| {d.name} | {score} | {better or 'not shown'} | ${t['cost_usd']:.3f} | "
                f"{t['turns']} | {t['tool_calls']} | {t['wall_s']} | {'n/a' if t.get('harness') == 'codex' else t['thinking_total_s']} | {sum(used) / len(used):.1f} |")
    for p in t["prompts"]:
        think = "n/a" if t.get("harness") == "codex" else p.get("thinking_s") or 0
        to_page = p.get("page_submitted_s") is not None and p.get("seen_video_s") is not None and round(p["page_submitted_s"] - p["seen_video_s"], 1)
        per_q.append(f"| {d.name} | {p['n']} | {p.get('question') or questions.get(p['n']) or ''} | {', '.join(a['answer'] for a in p.get('attempts') or [])} | "
                     f"{think} | {p.get('model_s')} | {to_page} | {p.get('page_time_used_s')} |")

out = f"""# Krillion daily dive, {day.name}

One run per model, high effort, StateSync browser tools, each in a clean throwaway Chrome profile, the Chrome window recorded. Score and percentile are read from each run's end screen (verified.json, with a still of the end screen in each run folder). Claude runs: Claude Code, cost as Claude Code reports it. GPT runs: Codex CLI (shell and web search off), cost from its token counts at list prices. Models played one after another on the same daily dive.

| Run | Score | Better than | Cost | Turns | Tool calls | Wall s | Thinking s | Avg clock s used (of 25) |
|---|---|---|---|---|---|---|---|---|
{chr(10).join(rows)}

## Per prompt

- Thinking s: time inside thinking blocks between the model receiving the prompt and issuing its answer. Codex does not report when reasoning starts or stops, so GPT runs show n/a (their reasoning tokens are in run.json).
- Model s: model receives the page showing the prompt, to the answer call being issued (all model time).
- Seen to entered s: model receives the prompt, to the answer landing on the page (answer box closes, from the video).
- Clock s used: answer box opens (25 s clock starts) to the answer landing, from the video.

| Run | # | Prompt | Answers typed | Thinking s | Model s | Seen to entered s | Clock s used |
|---|---|---|---|---|---|---|---|
{chr(10).join(per_q)}
"""
(day / "RESULTS.md").write_text(out, encoding="utf-8")
print(out)
