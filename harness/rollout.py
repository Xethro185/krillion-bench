"""Token use, timing and calls of a Codex desktop session (rollout JSONL): python rollout.py <file>"""
import json
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")
PRICES = {"gpt-6-luna": (0.1, 0.5, 0.01), "gpt-6.1-terra": (1, 5, 0.05), "gpt-6.2-sol": (2, 10, 0.1), "gpt-6.2-astra": (8, 40, 0.4)}
last, model, effort, kinds, first_t, last_t, user_msgs = None, None, None, Counter(), None, None, 0
for line in open(sys.argv[1], encoding="utf-8"):
    e = json.loads(line)
    t = e.get("timestamp")
    first_t = first_t or t
    last_t = t or last_t
    p = e.get("payload") or {}
    if e.get("type") == "turn_context":
        model, effort = p.get("model"), p.get("effort") or p.get("reasoning_effort")
    if e.get("type") == "response_item":
        kinds[p.get("type")] += 1
        if p.get("type") == "message" and p.get("role") == "user":
            user_msgs += 1
    if e.get("type") == "event_msg" and p.get("type") == "token_count" and p.get("info"):
        last = p["info"]
print("model", model, "effort", effort, "from", first_t, "to", last_t)
print("items", dict(kinds), "user messages", user_msgs)
if last:
    u = last.get("total_token_usage") or {}
    print("total usage", u)
    card = PRICES.get(model)
    if card:
        cached = u.get("cached_input_tokens", 0)
        cost = ((u.get("input_tokens", 0) - cached) * card[0] + cached * card[2] + u.get("output_tokens", 0) * card[1]) / 1e6
        print(f"estimated cost at list price: ${cost:.3f}")
