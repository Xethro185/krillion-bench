"""Krillion (krillion.io daily dive) played by Claude models through StateSync's
browser tools, one clean Chrome per run, the Chrome window recorded on its own.

  python krillion.py --model claude-haiku-5-5 --effort high --out runs/2026-11-21

Windows only (window pinning and screen capture use Win32 and ffmpeg's gdigrab).
The StateSync server is bin/statesync_mcp.exe beside this file, or the path in
KRILLION_MCP_SERVER.

Writes <out>/<model>-<effort>/: raw.jsonl (Claude Code stream with partial
messages), events.json (each stream line's wall-clock arrival), trace/ (the
StateSync server's per-call trace), screen.mp4 (the Chrome window only) and
run.json (timing anchors, cost, turns).
"""
import argparse
import ctypes
import ctypes.wintypes as wt
import json
import os
import shutil
import subprocess
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
SERVER = Path(os.environ.get("KRILLION_MCP_SERVER") or HERE / "bin" / "statesync_mcp.exe")
SS_TOOLS = ["navigate", "snapshot", "act", "script", "find", "read", "screenshot", "tabs", "devtools", "dialog"]

PROMPT = """Play today's Krillion daily dive at https://krillion.io (press BEGIN DESCENT to start).
There are 7 prompts, each with a short countdown timer. For each prompt, type one valid answer that you think the fewest other players will have given (rarer valid answers score higher) and submit it before the timer runs out.
Play all 7 prompts yourself and do not look up other players' answers.
When the game ends, report your final score, depth, any "better than X% of players" figure shown, and each prompt with your answer and the result shown for it."""

# Same task on a past day's dive, so a model run later plays the same seven prompts.
ARCHIVE_FIRST = "Play Krillion daily dive #{n} from its archive at https://krillion.io/archive (find dive #{n} there and start it)."

u = ctypes.windll.user32
ctypes.windll.shcore.SetProcessDpiAwareness(2)
WNDENUM = ctypes.WINFUNCTYPE(wt.BOOL, wt.HWND, wt.LPARAM)
u.SetWindowPos.argtypes = [wt.HWND, wt.HWND, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_uint]
TOPMOST, SWP_SHOWWINDOW, SWP_NOACTIVATE = -1, 0x0040, 0x0010


def cls(h):
    b = ctypes.create_unicode_buffer(256)
    u.GetClassNameW(h, b, 256)
    return b.value


def rect(h):
    r = wt.RECT()
    u.GetWindowRect(h, ctypes.byref(r))
    return [r.left, r.top, r.right - r.left, r.bottom - r.top]


def window_title(h):
    b = ctypes.create_unicode_buffer(512)
    u.GetWindowTextW(h, b, 512)
    return b.value



def chrome_windows():
    out = []

    def top(h, _):
        if u.IsWindowVisible(h) and cls(h) == "Chrome_WidgetWin_1" and u.GetWindowTextLengthW(h):
            out.append(h)
        return True
    u.EnumWindows(WNDENUM(top), 0)
    return out


class Pin:
    """Keeps the run's new Chrome window exactly on `box` and on top, so a
    fixed-region capture of `box` records that window and nothing else."""

    def __init__(self, box, known, window=None):
        self.box, self.known, self.window, self.stop = box, set(known), window, False
        self.thread = threading.Thread(target=self.run, daemon=True)
        self.thread.start()

    def run(self):
        while not self.stop:
            if not (self.window and u.IsWindow(self.window)):
                new = [h for h in chrome_windows() if h not in self.known]
                self.window = new[0] if new else None
            h = self.window
            if h:
                if u.IsIconic(h):
                    u.ShowWindow(h, 9)
                flags = SWP_SHOWWINDOW | SWP_NOACTIVATE if rect(h) != self.box else 0x0001 | 0x0002 | SWP_NOACTIVATE
                u.SetWindowPos(h, TOPMOST, *self.box, flags)
            time.sleep(0.25)

    def close(self):
        self.stop = True
        self.thread.join()
        if self.window and u.IsWindow(self.window):  # the user's own window: no longer kept on top
            u.SetWindowPos(self.window, -2, 0, 0, 0, 0, 0x0001 | 0x0002 | SWP_NOACTIVATE)


def clean_env():
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith(("CLAUDE", "STATESYNC"))}
    env["PATH"] = os.pathsep.join(p for p in env["PATH"].split(os.pathsep) if "terminal-sessions" not in p)
    env["MCP_TIMEOUT"] = "90000"
    # MCP tools load up front: deferred loading would need ToolSearch, which --tools leaves out.
    env["ENABLE_TOOL_SEARCH"] = "false"
    return env


def server_args(d, x, y):
    return ["--approve", "once", "--window-at", f"{x},{y}", "--trace", str(d / "trace"), "--scripts", str(d / "scripts.json")]


def claude_cmd(args, d, x, y):
    config = d / "mcp.json"
    config.write_text(json.dumps({"mcpServers": {"ss": {"command": str(SERVER), "args": server_args(d, x, y)}}}), encoding="utf-8")
    allowed = [f"mcp__ss__browser_{t}" for t in SS_TOOLS]
    claude = shutil.which("claude", path=clean_env()["PATH"]) or "claude"
    return [claude, "-p", PROMPT, "--model", args.model, "--effort", args.effort,
            "--output-format", "stream-json", "--verbose", "--include-partial-messages",
            "--permission-mode", "bypassPermissions", "--no-chrome", "--setting-sources", "project",
            "--strict-mcp-config", "--mcp-config", str(config), "--tools", "Read", "--allowedTools", ",".join(allowed),
            "--max-turns", "150", "--max-budget-usd", str(args.budget), "--no-session-persistence"]


def codex_cmd(args, d, x, y):
    # User config ignored (its plugins and computer-use notifier); shell and web search off so the browser tools are the only way in.
    toml = lambda v: json.dumps(v)
    return [shutil.which("codex", path=clean_env()["PATH"]) or "codex", "exec", "--json", "-m", args.model, "-c", f"model_reasoning_effort={toml(args.effort)}",
            "--ignore-user-config", "--skip-git-repo-check", "--dangerously-bypass-approvals-and-sandbox", "--ephemeral", "-C", str(d),
            "-c", "features.unified_exec=false", "-c", "features.shell_tool=false", "-c", 'web_search="disabled"',
            "-c", f"mcp_servers.ss.command={toml(str(SERVER))}", "-c", f"mcp_servers.ss.args={toml(server_args(d, x, y))}",
            "-c", "mcp_servers.ss.tool_timeout_sec=300", "-c", "mcp_servers.ss.startup_timeout_sec=60", PROMPT]


def cic_cmd(args, d, x, y):
    """Claude Code with Claude in Chrome: the user's own Chrome and extension, no StateSync tools."""
    claude = shutil.which("claude", path=clean_env()["PATH"]) or "claude"
    return [claude, "-p", PROMPT, "--model", args.model, "--effort", args.effort,
            "--output-format", "stream-json", "--verbose", "--include-partial-messages",
            "--permission-mode", "bypassPermissions", "--chrome", "--setting-sources", "project",
            "--strict-mcp-config", "--mcp-config", '{"mcpServers":{}}', "--tools", "Read",
            "--max-turns", "150", "--max-budget-usd", str(args.budget), "--no-session-persistence"]


def codex_chrome_cmd(args, d, x, y):
    """Codex with OpenAI's Chrome plugin (browser use in the user's own Chrome), no StateSync tools.
    The user config stays on because the plugin lives there; the in-app browser and computer use are turned off."""
    toml = lambda v: json.dumps(v)
    return [shutil.which("codex", path=clean_env()["PATH"]) or "codex", "exec", "--json", "-m", args.model, "-c", f"model_reasoning_effort={toml(args.effort)}",
            "--skip-git-repo-check", "--dangerously-bypass-approvals-and-sandbox", "--ephemeral", "-C", str(d),
            "-c", 'web_search="disabled"', "-c", 'plugins."browser@openai-bundled".enabled=false',
            "-c", 'plugins."unified-computer-use@openai-bundled".enabled=false', "-c", "features.computer_use=false", PROMPT]



def opencode_cmd(args, d, x, y):
    (d / "opencode.json").write_text(json.dumps({
        "$schema": "https://opencode.ai/config.json",
        "mcp": {"ss": {"type": "local", "command": [str(SERVER), *server_args(d, x, y)], "enabled": True, "timeout": 60000}},
        "tools": {t: False for t in ["bash", "edit", "write", "patch", "webfetch", "websearch", "task", "todowrite", "todoread"]},
    }), encoding="utf-8")
    return [shutil.which("opencode", path=clean_env()["PATH"]) or "opencode", "run", "--standalone", "--format", "json", "--thinking", "--auto", "-m", args.model, PROMPT]


def run(args):
    global PROMPT
    if args.archive:
        PROMPT = ARCHIVE_FIRST.format(n=args.archive) + PROMPT[PROMPT.index("\n"):]
    d = args.out / f"{args.model.split('/')[-1].removeprefix('claude-')}-{args.effort}{'-' + args.harness if args.harness in ('cic', 'codex-chrome', 'manual') else ''}"
    if (d / "run.json").exists():
        raise SystemExit(f"{d} already has a run")
    d.mkdir(parents=True, exist_ok=True)
    x, y, w, h = args.box
    cmd = {"claude": claude_cmd, "codex": codex_cmd, "opencode": opencode_cmd, "cic": cic_cmd, "codex-chrome": codex_chrome_cmd,
           "manual": lambda *_: None}[args.harness](args, d, x, y)

    window = None
    if args.harness in ("cic", "codex-chrome", "manual") and not args.no_record:
        # The user's own Chrome: the Krillion window they placed on the second monitor is the one recorded.
        on_second = [h for h in chrome_windows() if rect(h)[0] >= x - 400 and "Krillion" in window_title(h)]
        if len(on_second) != 1:
            raise SystemExit(f"expected one Chrome window on the second monitor, found {len(on_second)}")
        window = on_second[0]
    pin = Pin(args.box, chrome_windows(), window) if not args.no_record else None
    video = d / "screen.mp4"
    ff = None if args.no_record else subprocess.Popen(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "gdigrab", "-framerate", "30", "-draw_mouse", "0",
                           "-offset_x", str(x), "-offset_y", str(y), "-video_size", f"{w}x{h}", "-i", "desktop",
                           *(["-c:v", "h264_nvenc", "-preset", "p6", "-rc", "vbr", "-cq", "17"] if args.nvenc else ["-c:v", "libx264", "-preset", "veryfast", "-crf", "17"]),
                           "-pix_fmt", "yuv420p", str(video)],
                          stdin=subprocess.PIPE)
    time.sleep(1.0)
    video_t0 = time.time()  # ffmpeg's first frame lands within ~0.2 s of this
    events, started = [], time.time()
    print(f"start {d.name}", flush=True)
    with open(d / "raw.jsonl", "w", encoding="utf-8") as raw:
        if cmd is None:  # someone else drives the run (the Codex desktop app): record until a STOP file appears
            while not (d / "STOP").exists() and time.time() - started < args.timeout:
                time.sleep(0.5)
        else:
            proc = subprocess.Popen(cmd, cwd=d, env=clean_env(), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                    text=True, encoding="utf-8", errors="replace")
            timer = threading.Timer(args.timeout, lambda: subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True))
            timer.start()
            try:
                for line in proc.stdout:
                    events.append(round(time.time(), 3))
                    raw.write(line)
                    raw.flush()
            finally:
                proc.wait()
                timer.cancel()
    ended = time.time()
    time.sleep(2.0)
    if ff:
        ff.communicate(b"q", timeout=60)
    if pin:
        pin.close()
    (d / "events.json").write_text(json.dumps(events), encoding="utf-8")
    result = {}
    for line in (d / "raw.jsonl").read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("type") in ("result", "turn.completed") or "total_cost_usd" in e:
            result = e
    info = {"harness": args.harness, "model": args.model, "effort": args.effort, "video_t0": video_t0, "claude_started": started, "claude_ended": ended,
            "box": args.box, "cost_usd": result.get("total_cost_usd"), "turns": result.get("num_turns"),
            "subtype": result.get("subtype"), "duration_ms": result.get("duration_ms"), "final": result.get("result") or "",
            "usage": result.get("usage"), "modelUsage": result.get("modelUsage")}
    (d / "run.json").write_text(json.dumps(info, indent=1), encoding="utf-8")
    print(f"done  {d.name}: {ended - started:.0f}s ${info['cost_usd']} {info['turns']} turns {info['subtype']}", flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--harness", choices=["claude", "codex", "opencode", "cic", "codex-chrome", "manual"], default="claude")
    p.add_argument("--archive", type=int, help="play this past dive number from the archive instead of today's")
    p.add_argument("--no-record", action="store_true", help="no video and no window pinning (metrics only)")
    p.add_argument("--nvenc", action="store_true", help="encode the recording on an NVIDIA GPU instead of with libx264")
    p.add_argument("--model", required=True)
    p.add_argument("--effort", default="high")
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--box", type=int, nargs=4, default=[2232, 176, 1296, 1000], help="window x y w h; keep 1296x1000, vidtimes.py looks for the game's button at a fixed spot in it")
    p.add_argument("--budget", default="8")
    p.add_argument("--timeout", type=int, default=1200)
    args = p.parse_args()
    args.out = args.out.resolve()
    run(args)


if __name__ == "__main__":
    main()
