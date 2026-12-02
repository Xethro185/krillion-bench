"""Per-prompt timing for one Krillion run directory (from krillion.py).

  python analyse.py runs/2026-11-21/haiku-5-5-high

Every stream line has a wall-clock arrival (events.json). For each of the 7
prompts it reports:
  seen      the tool result that first showed "PROMPT n OF 7" reaches the model
  answered  the tool call that typed the answer is issued (model done)
  entered   that call's result comes back (answer typed and submitted)
  thinking  seconds inside thinking blocks between seen and answered
  model     answered - seen (all model time, thinking or not)
Times are also given relative to the video's first frame, so they can be
checked against screen.mp4. Writes timing.json beside the run.
"""
import json
import re
import sys
from pathlib import Path

from vidtimes import answer_box_spans

PROMPT_RE = re.compile(r"PROMPT (\d) OF 7")
# $ per million tokens (input, output, cached input), models.dev 21 Nov 2026, under 272K context.
PRICES = {"gpt-6-luna": (0.1, 0.5, 0.01), "gpt-6.1-terra": (1, 5, 0.05), "gpt-6.2-sol": (2, 10, 0.1), "gpt-6.2-astra": (8, 40, 0.4)}


def text_of(content):
    if isinstance(content, str):
        return content
    return "\n".join(c.get("text", "") for c in content or [] if isinstance(c, dict))


def typed_text(name, inp):
    """The answer a call types, if it types one."""
    if name.endswith("browser_batch") or name.endswith("computer"):  # Claude in Chrome
        acts = inp.get("actions") or [{"input": inp}]
        for a in acts:
            i = a.get("input") or {}
            if i.get("action") == "type" and i.get("text"):
                return i["text"]
        return None
    if name.endswith("browser_act"):
        for s in inp.get("steps") or []:
            if s.get("action") == "type" and s.get("text"):
                return s["text"]
    if name.endswith("browser_script"):
        m = re.search(r"type\(\s*[^,]+,\s*(['\"`])(.+?)\1", inp.get("code") or "")
        if m:
            return m.group(2)
        m = re.search(r"for\s*\(\s*const\s+\w+\s+of\s*\[\s*(['\"`])(.+?)\1", inp.get("code") or "")
        m = m or re.search(r"\[\s*/[^/]+/\w*\s*,\s*(['\"`])(.+?)\1", inp.get("code") or "")  # [[/prompt/, answer]] rules
        if m:  # candidates tried in turn: the first one
            return m.group(2)
    return None


def main(d):
    d = Path(d)
    times = json.loads((d / "events.json").read_text(encoding="utf-8"))
    run = json.loads((d / "run.json").read_text(encoding="utf-8"))
    t0 = run["video_t0"]
    lines = (d / "raw.jsonl").read_text(encoding="utf-8", errors="replace").splitlines()

    thinking, open_think, calls, results = [], {}, {}, []
    block_types = {}
    meta = {"messages": [], "usage": None}
    for t, line in zip(times, lines):
        try:
            e = json.loads(line)
        except ValueError:
            continue
        it = e.get("item") or {}
        if it.get("type") == "mcp_tool_call":  # codex exec --json
            if e["type"] == "item.started":
                calls[it["id"]] = {"name": it["tool"], "input": it.get("arguments") or {}, "issued": t}
            elif e["type"] == "item.completed" and it["id"] in calls:
                res = it.get("result") or {}
                calls[it["id"]].update(returned=t, text=text_of(res.get("content")) or str(it.get("error") or ""), error=it.get("status") != "completed")
            continue
        if it.get("type") == "agent_message":
            meta["messages"].append(it.get("text") or "")
            continue
        if e.get("type") == "turn.completed":
            meta["usage"] = e.get("usage")
            continue
        if e["type"] == "stream_event":
            ev = e["event"]
            if ev["type"] == "content_block_start":
                block_types[ev["index"]] = ev["content_block"]["type"]
                if ev["content_block"]["type"] in ("thinking", "redacted_thinking"):
                    open_think[ev["index"]] = t
            elif ev["type"] == "content_block_stop" and ev["index"] in open_think:
                thinking.append((open_think.pop(ev["index"]), t))
        elif e["type"] == "assistant":
            for b in e["message"]["content"]:
                if b["type"] == "tool_use" and b["id"] not in calls:
                    calls[b["id"]] = {"name": b["name"].split("__")[-1], "input": b["input"], "issued": t}
        elif e["type"] == "user":
            for b in e["message"].get("content") or []:
                if isinstance(b, dict) and b.get("type") == "tool_result":
                    c = calls.get(b["tool_use_id"])
                    if c:
                        c["returned"] = t
                        c["text"] = text_of(b.get("content"))
                        c["error"] = bool(b.get("is_error"))
                    results.append((t, b["tool_use_id"]))

    ordered = sorted(calls.values(), key=lambda c: c["issued"])
    seen = {}
    for c in ordered:
        for n in PROMPT_RE.findall(c.get("text", "")):
            n = int(n)
            # The prompt is on screen once its answer box is: a result card already shows the next prompt's number.
            if n not in seen:
                patterns = [rf'PROMPT {n} OF 7"[^\n]*\n[^\n]*StaticText "([^"]+)"', rf'"PROMPT {n} OF 7",\s*"((?:[^"\\]|\\.)+)"',
                            rf'PROMPT {n} OF 7(?:\\n|\n)((?:(?!\\n)[^\n])+)', r'"prompt":"((?:[^"\\]|\\.)+)"']
                # The first that finds the question, not a label such as SCORE.
                m = next((m for p in patterns for m in [re.search(p, c["text"])] if m and re.search("[a-z]", m.group(1))), None)
                if not (m or "Your answer" in c["text"]):
                    continue
                seen[n] = {"t": c["returned"], "question": m.group(1).split('"')[0] if m else None}

    prompts = []
    spans = answer_box_spans(d)
    prompts_answers = {}

    def landed(c):
        """The call types an answer that the page later shows (a guarded script may skip typing; a rejected call types nothing)."""
        a = typed_text(c["name"], c["input"])
        if not a or "not executed" in c.get("text", "")[:300]:
            return False
        later = " ".join([x.get("text", "") for x in ordered if x["issued"] >= c["issued"]] + [run["final"] or ""] + meta["messages"]).lower()
        return any(w in later for w in re.findall(r"\w{4,}", a.lower())) or "type " in c.get("text", "")
    if len(spans) == 7:
        # Uniform across harnesses: prompt n's answer is the first typing call after the previous answer landed
        # (from the video), and the model acted on the last result it had before issuing it. The page text above
        # only supplies the question.
        for n in range(1, 8):
            lo, hi = t0 + (spans[n - 2][1] if n > 1 else 0), t0 + spans[n - 1][1]
            prev = (prompts_answers.get(n - 1) or "").lower()
            first = next((c for c in ordered if lo < c["issued"] <= hi and landed(c) and typed_text(c["name"], c["input"]).lower() != prev), None)
            if first:
                prompts_answers[n] = typed_text(first["name"], first["input"])
            before = [c["returned"] for c in ordered if "returned" in c and c["returned"] <= (first or {}).get("issued", 0)]
            if first and before:
                seen[n] = {"t": max(before), "question": (seen.get(n) or {}).get("question")}
    for n in range(1, 8):
        s = seen.get(n)
        if not s:
            prompts.append({"n": n, "seen": None})
            continue
        nxt = seen.get(n + 1, {}).get("t", float("inf"))
        typing = [c for c in ordered if s["t"] <= c["issued"] < nxt and landed(c)]
        attempts = [{"answer": typed_text(c["name"], c["input"]), "issued_s": round(c["issued"] - s["t"], 2),
                     "entered_s": round(c.get("returned", c["issued"]) - s["t"], 2), "tool": c["name"]} for c in typing]
        first = typing[0] if typing else None
        think = sum(max(0, min(e, first["issued"]) - max(b, s["t"])) for b, e in thinking) if first else None
        calls_before = len([c for c in ordered if s["t"] <= c["issued"] < (first["issued"] if first else nxt)])
        prompts.append({
            "n": n, "question": s["question"], "seen_video_s": round(s["t"] - t0, 2),
            "answer": first and typed_text(first["name"], first["input"]),
            "model_s": first and round(first["issued"] - s["t"], 2),
            "thinking_s": think is not None and round(think, 2) or think,
            "entered_s": first and round(first.get("returned", first["issued"]) - s["t"], 2),
            "entered_video_s": first and round(first.get("returned", first["issued"]) - t0, 2),
            "look_calls_before_answer": calls_before, "attempts": attempts,
        })

    if run.get("harness") == "codex" and meta["usage"]:
        card, u = PRICES[run["model"]], meta["usage"]
        cached = u.get("cached_input_tokens", 0)
        run["cost_usd"] = round(((u["input_tokens"] - cached) * card[0] + cached * card[2] + u["output_tokens"] * card[1]) / 1e6, 4)
        run["turns"] = len(ordered) + 1  # one model request per tool call, plus the final answer
        run["final"] = meta["messages"][-1] if meta["messages"] else ""
        run["usage"] = u
        (d / "run.json").write_text(json.dumps(run, indent=1), encoding="utf-8")
    out = {"harness": run.get("harness", "claude"), "model": run["model"], "effort": run["effort"], "cost_usd": run["cost_usd"], "turns": run["turns"],
           "wall_s": round(run["claude_ended"] - run["claude_started"], 1), "tool_calls": len(ordered),
           "thinking_total_s": round(sum(e - b for b, e in thinking), 1), "prompts": prompts, "final": run["final"]}
    (d / "timing.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    print(f"{run['model']} {run['effort']}: ${run['cost_usd']:.3f}, {run['turns']} turns, {len(ordered)} calls, {out['wall_s']} s")
    print(f"{'#':>2} {'seen@vid':>8} {'think':>6} {'model':>6} {'entered':>7}  answer | question")
    for p in prompts:
        if p.get("seen_video_s") is None:
            print(f"{p['n']:>2} never seen")
            continue
        print(f"{p['n']:>2} {p['seen_video_s']:>8} {p['thinking_s'] or 0:>6} {p['model_s'] or 0:>6} {p['entered_s'] or 0:>7}  {p['answer']} | {p['question']}")


if __name__ == "__main__":
    main(sys.argv[1])
