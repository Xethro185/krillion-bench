"""The run's conversation, one line per call and result: python dump.py <run dir>"""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
for line in (Path(sys.argv[1]) / "raw.jsonl").read_text(encoding="utf-8").splitlines():
    e = json.loads(line)
    if e.get("type") == "assistant":
        for b in e["message"]["content"]:
            if b["type"] != "thinking":
                print("A", b["type"], json.dumps(b.get("input") or b.get("text"), ensure_ascii=False)[:int(sys.argv[2]) if len(sys.argv) > 2 else 400])
    elif e.get("type") == "user":
        for b in e["message"]["content"]:
            c = b.get("content")
            c = c if isinstance(c, str) else " ".join(x.get("text", "<img>") for x in c or [])
            print("U", c[:600].replace("\n", " | "))
