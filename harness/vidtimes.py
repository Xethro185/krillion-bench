"""When the answer box is on screen in a run's screen.mp4: the game shows it
when a prompt's 25 s clock starts and removes it when the answer is in.

  python vidtimes.py runs/2026-11-21/haiku-5-5-high

Reads a small crop around the DIVE button at 10 fps and reports each interval
where it is visible, in seconds from the video's first frame. Adds them to
timing.json as page_clock_start_s / page_submitted_s per prompt.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

FPS = 10
# The DIVE button in a 1296x1000 capture of the pinned window.
X, Y, W, H = 880, 840, 60, 28


def is_button(px):
    r, g, b = px.reshape(-1, 3).mean(axis=0)
    return r > 110 and r > g + 40 and r > b + 15


def answer_box_spans(d):
    run = json.loads((Path(d) / "run.json").read_text(encoding="utf-8"))
    # Claude in Chrome's window (bookmarks bar and debugging banner) puts the page 1280x815 at the window's bottom,
    # and the window jumps 40 px for a moment now and then: the button is looked for at both places.
    spots = [(878, 836), (880, 880)] if run.get("harness") in ("cic", "codex-chrome") else [(X, Y)]
    on = None
    for x, y in spots:
        raw = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(Path(d) / "screen.mp4"),
                              "-vf", f"fps={FPS},crop={W}:{H}:{x}:{y}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                             capture_output=True, check=True).stdout
        here = [is_button(f) for f in np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)]
        on = here if on is None else [a or b for a, b in zip(on, here)]
    spans, start = [], None
    for i, v in enumerate(on + [False]):
        if v and start is None:
            start = i
        elif not v and start is not None:
            if i - start >= 5:  # half a second: not a flicker
                if spans and start / FPS - spans[-1][1] < 1.0:  # a spelling-correction prompt between two submits
                    spans[-1][1] = round(i / FPS, 1)
                else:
                    spans.append([round(start / FPS, 1), round(i / FPS, 1)])
            start = None
    return spans


def main(d):
    d = Path(d)
    spans = answer_box_spans(d)
    print(spans)
    tpath = d / "timing.json"
    timing = json.loads(tpath.read_text(encoding="utf-8"))
    timing["page_answer_box_spans"] = spans
    # Each prompt's clock-start is the first span that opens after the model's previous answer went in.
    prev_end = 0
    for p in timing["prompts"]:
        span = next((s for s in spans if s[1] > prev_end + 0.5 and (p.get("seen_video_s") is None or s[1] >= p["seen_video_s"])), None)
        if span:
            p["page_clock_start_s"], p["page_submitted_s"] = span
            p["page_time_used_s"] = round(span[1] - span[0], 1)
            if p.get("seen_video_s") is not None:
                p["seen_after_clock_s"] = round(p["seen_video_s"] - span[0], 1)
            prev_end = span[1]
    tpath.write_text(json.dumps(timing, indent=1), encoding="utf-8")
    for p in timing["prompts"]:
        print(p["n"], p.get("page_clock_start_s"), p.get("page_submitted_s"), "used", p.get("page_time_used_s"),
              "model saw it", p.get("seen_after_clock_s"), "s after clock start")


if __name__ == "__main__":
    main(sys.argv[1])
