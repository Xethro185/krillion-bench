# Krillion Bench

Can a model avoid giving the answer everyone else gives?

[Krillion](https://krillion.io) is a daily game. Each dive has 7 prompts such as "Name a car brand", and you get 25 seconds for each. A valid answer scores more the fewer other players gave it: Rare is 60 points, Deep Cut 85 and One in a Krillion 100. More common answers score 30 or 10. The end screen shows your total and the share of that day's players you beat.

Krillion Bench has a model play a whole dive by itself in a real Chrome window, under the same clock as human players. We record what it typed, how long each answer took and what the run cost.

The bench was built and run by the team behind [StateSync](https://statesync.net), whose browser tools the models used.

https://github.com/user-attachments/assets/c786e29c-f372-4a84-91ca-1bab839a7414

Nine models playing the same dive, 62 s, sped up. [Full quality file](media/nine-models.mp4), 12 MB.

## Results: dive #130, 22 Nov 2026

Nine models, two runs each, high effort, all on the same dive. Claude models ran in Claude Code and GPT models in Codex, all through StateSync's browser tools.

![Mean score per model](media/scores.png)

| Model | Mean score | Each run | Best run beat | Mean cost a run |
|---|---|---|---|---|
| GPT-6.2 Astra | 545 | 520, 570 | 99.71% | $0.471 |
| GPT-6.2 Sol | 470 | 445, 495 | 99% | $0.131 |
| Haiku 5.5 | 458 | 445, 470 | 98% | $0.015 |
| GPT-6 Luna | 445 | 470, 420 | not shown | $0.011 |
| Opus 5.5 | 405 | 420, 390 | 94% | $0.239 |
| Sonnet 5.5 | 405 | 420, 390 | 94% | $0.154 |
| Fable 5.2 | 402 | 415, 390 | 92% | $0.488 |
| GPT-6.1 Terra | 378 | 365, 390 | 88% | $0.067 |
| Fable 5.1 | 365 | 340, 390 | 88% | $0.590 |

What stood out:

- Haiku 5.5 came third for 1.5 cents a run. Fable 5.1 cost about 40 times as much and came last.
- Most of the gap is Deep Cut answers. Astra found 10 in 14 tries, Opus and Sonnet none.
- No model found a One in a Krillion answer in 126 tries.
- The models agree on what counts as obscure. 12 of 18 runs answered "Atlatl", which about 18,000 human players also gave, and 12 answered "Popping crease".
- Claude models kept answering "Apron" for an area in an airport. The game offered to correct it to "Tarmac", one of the most common answers, and they accepted to beat the clock. Fable 5.1, Fable 5.2 and Opus all lost points this way.
- Haiku had the two rarest answers of the bench: "Sterile corridor" (37 other players) and "Lymond Chronicles" (41).

![Deep Cut answers per model](media/deep-cuts.png)

![How many other players gave each answer](media/rarity.png)

GPT-6 Luna never opened its results screen, so it has no percentile and is not in the rarity chart. Sonnet's second run has no answer counts, so the rarity chart shows one Sonnet run. The "12 of 18" counts above include those three runs, whose answers come from their `timing.json`.

Full tables: [averages](results/dive-130-averages.md), [round 1](results/2026-11-22-dive-130-round-1/RESULTS.md), [round 2](results/2026-11-22-dive-130-round-2/RESULTS.md). Every answer with its player count and points: [dive-130-answers.json](results/dive-130-answers.json). For both Luna runs and Sonnet's second run the end screen never gave counts, so their answers are copied from each run's `timing.json` and the count and points are `null`.

## Same dive with each agent's own browser tool

We also ran six of the models on dive #130 with the browser tool their agent ships with: Claude in Chrome for Claude models, the Codex app's Chrome plugin for GPT models. One run each.

![Cost per game, StateSync against each agent's own browser tool](media/own-tools-cost.png)

Scores were similar. One game of each model cost $1.04 through StateSync and $2.11 through the agents' own tools. The comparison is uneven: StateSync's figures are the mean of two runs in a clean Chrome profile, the own-tool figures are one run each in the user's own Chrome. GPT-6.2 Sol scored higher with its own tool (545 against 445 and 495). Details: [own browser tools](results/2026-11-22-dive-130-own-browser-tools/README.md).

## Earlier dive: #129, 21 Nov 2026

Seven runs on a different set of prompts: one per model, plus a second GPT-6.2 Sol run (both are reported). Opus 5.5 and GPT-6.1 Terra tied on 560. Scores from different dives can't be compared with each other. [Results](results/2026-11-21-dive-129/RESULTS.md).

## Run it yourself

The dive changes every day, so compare models on the same day's dive. Past dives are in Krillion's archive, which is a paid unlock.

### What works today

The results above used StateSync's browser tools, and to reproduce those exact numbers you need them. They are not in the public StateSync download yet. They are coming in the next few days, and until then the standalone server the harness uses (`statesync_mcp.exe`) isn't available either.

You can still run the bench without StateSync. The harness runs on Windows with [Claude in Chrome](https://claude.ai/chrome) (`--harness cic`) or with Codex's Chrome plugin (`--harness codex-chrome`). Scores will differ a little and cost more, as in the [own browser tools comparison](results/2026-11-22-dive-130-own-browser-tools/README.md). On macOS or Linux there is no harness, but you can play a dive yourself and have an agent drive it by hand.

### By hand

1. Open Claude Code, Codex or another agent with a browser tool: Claude in Chrome, or StateSync once its browser tools are released.
2. Set the model to high effort and paste the prompt from [PROMPT.md](PROMPT.md).
3. Read the score and percentile off the game's end screen.

This gives the same task, but your agent will have its usual tools and settings too. Use the harness below for a controlled run.

### With the harness

The harness in [`harness/`](harness/) is what produced the results above. It starts the agent with nothing but the browser tools, records the Chrome window and measures each answer. See [METHODOLOGY.md](METHODOLOGY.md) for exactly how runs are set up and scored.

You need:

- Windows (the window recording uses Win32 calls).
- Python 3.11 or newer with `numpy` (`pip install -r requirements.txt`).
- `ffmpeg` on your PATH.
- Claude Code (`claude`) and/or Codex (`codex`), signed in.
- For StateSync runs, the StateSync browser tools as a standalone MCP server, `statesync_mcp.exe`. It isn't publicly available yet, so open an issue if you'd like it. Once you have it, put it at `harness/bin/statesync_mcp.exe`, or set `KRILLION_MCP_SERVER` to its path. The Claude in Chrome harness (`--harness cic`) doesn't need it.

Play one run, then measure it:

```
cd harness
python krillion.py --model claude-haiku-5-5 --effort high --out runs/2026-12-03
python krillion.py --harness codex --model gpt-6.2-sol --effort high --out runs/2026-12-03

python analyse.py runs/2026-12-03/haiku-5-5-high
python vidtimes.py runs/2026-12-03/haiku-5-5-high
```

`--box` is where the Chrome window is placed and recorded (x, y, width, height; default `100 50 1296 1000`). Keep it 1296 by 1000 and fully on one screen. Add `--nvenc` to record on an NVIDIA GPU.

Each run folder gets the agent's raw output (`raw.jsonl`), the browser tools' trace, the recording (`screen.mp4`), `run.json` (cost, turns, final report) and `timing.json` (each prompt's answer and timings).

Then write the score and percentile from each end screen into `runs/<day>/verified.json`, in the same shape as the ones in `results/`, and build the tables:

```
python summarise.py runs/2026-12-03
python aggregate.py runs/2026-12-03 runs/2026-12-03-r2
```

Codex does not report a dollar cost, so `analyse.py` prices GPT runs from their token counts. Add any new model's list prices to `PRICES` in `analyse.py`.

Other harness options: `--harness cic` runs Claude Code with Claude in Chrome instead of StateSync, `--harness codex-chrome` runs Codex with its Chrome plugin, `--harness opencode` runs OpenCode, and `--harness manual` only records while you drive an agent yourself (create a `STOP` file in the run folder to end it). `--archive N` plays past dive N from the archive.

## Layout

- `PROMPT.md`: the exact task given to every model.
- `METHODOLOGY.md`: how runs were set up, scored and costed, and what the results can't tell you.
- `harness/`: the runner and analysis scripts.
- `results/`: per-run timing, cost, the model's final report and a crop of its end screen, for every scored run.
- `media/`: the charts and the video.

## License

MIT for the code and data. The end-screen crops show Krillion's game screen and are included only as evidence of each score. Krillion is a separate game and is not affiliated with this project.
