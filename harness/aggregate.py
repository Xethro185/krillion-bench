"""Best and mean per model across rounds of the same dive.

  python aggregate.py runs/2026-11-22 runs/2026-11-22-r2

Each round folder needs verified.json (score and percentile read off the end
screen) and each run's timing.json. Writes AVERAGES.md beside the first round.
"""
import json
import sys
from pathlib import Path
from statistics import mean

sys.stdout.reconfigure(encoding="utf-8")
rounds = [Path(p) for p in sys.argv[1:]]
by_model = {}
for r in rounds:
    verified = json.loads((r / "verified.json").read_text(encoding="utf-8"))
    for name, v in verified.items():
        if name.startswith("_") or not (r / name / "timing.json").exists():
            continue
        score, better = v
        t = json.loads((r / name / "timing.json").read_text(encoding="utf-8"))
        used = [p["page_time_used_s"] for p in t["prompts"] if p.get("page_time_used_s") is not None]
        by_model.setdefault(name, []).append({"round": r.name, "score": score, "better": better, "cost": t["cost_usd"],
                                              "wall": t["wall_s"], "clock": mean(used) if used else None})

rows = []
for name, runs in sorted(by_model.items(), key=lambda kv: -mean(x["score"] for x in kv[1])):
    best = max(runs, key=lambda x: x["score"])
    clocks = [x["clock"] for x in runs if x["clock"] is not None]
    clock = f"{mean(clocks):.1f}" if clocks else "n/a"
    rows.append(f"| {name} | {len(runs)} | {best['score']} ({best['better'] or 'not shown'}) | {mean(x['score'] for x in runs):.0f} | "
                f"{', '.join(str(x['score']) for x in runs)} | ${mean(x['cost'] for x in runs):.3f} | "
                f"{mean(x['wall'] for x in runs):.0f} | {clock} |")

out = f"""# Krillion dive, best and average per model

Rounds: {', '.join(r.name for r in rounds)}. Same dive in every round; scores read off each run's end screen.

| Model (high effort) | Runs | Best (better than) | Mean score | Each run | Mean cost | Mean wall s | Mean clock s used per prompt (of 25) |
|---|---|---|---|---|---|---|---|
{chr(10).join(rows)}
"""
(rounds[0] / "AVERAGES.md").write_text(out, encoding="utf-8")
print(out)
