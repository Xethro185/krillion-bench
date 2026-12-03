# Methodology

## Setup

- **Task.** The prompt in [PROMPT.md](PROMPT.md). The model plays the whole dive alone. Nobody clicks or types for it.
- **Effort.** High for every model.
- **Same dive.** All runs of a day played that day's dive, so every model got the same 7 prompts. Models ran one after another, not at the same time.
- **Browser.** For the StateSync runs, the StateSync browser server opened a fresh, throwaway Chrome profile for every run, so no run could see a previous run's game state.
- **Claude runs** used Claude Code in print mode with only the StateSync browser tools and the Read tool. Shell, web search and web fetch were not available. Only the project's settings were loaded, sessions were not saved, and runs were capped at 150 turns and $8.
- **GPT runs** used the Codex CLI with the user's config ignored, shell and web search turned off, and the StateSync browser server as the only MCP server.
- **Recording.** The Chrome window was held at a fixed size and position and recorded on its own at 30 fps.

The exact command lines are in `harness/krillion.py`.

## Scoring

- The score and "better than X% of players" figure were read by hand off each run's end screen in its recording. They are in each round's `verified.json`, and a still of the end screen is in each run folder.
- When a model never opened the results screen (GPT-6 Luna in all its runs), the score comes from the in-game counter and there is no percentile.
- How many other players gave each answer, and the points for it, come from the game's end-of-dive summary (`results/dive-130-answers.json`). These counts are what the game showed when that run finished. They grow through the day as more people play. Both Luna runs and Sonnet's second run have no counts, so their entries hold the answers from `timing.json` with `null` for count and points.

## Cost

- Claude runs: the total cost Claude Code reports for the run.
- GPT runs: Codex reports token counts but no cost, so cost is input, cached input and output tokens at list price (models.dev, 21 Nov 2026). The prices are in `harness/analyse.py`.

## Timing

`analyse.py` and `vidtimes.py` time each prompt from the agent's event stream and the recording:

- **Model s**: from the model receiving the page with the prompt to it sending the call that types its answer.
- **Thinking s**: time inside thinking blocks within that span (Claude only; Codex does not report it).
- **Clock s used**: from the game's 25 second clock starting to the answer landing, read from the video.

For a few prompts the timing could not be matched to an answer (for example prompts 4 to 7 of Fable 5.2's first run on dive #130). Their scores and answers still come from the end screen.

## Runs left out

Nine runs were stopped before they produced a score and are not in the results. None were dropped for scoring badly. The reasons:

- Codex signed out or its sign-in was revoked mid-run (four runs).
- The archive replay of dive #129 needed a paid unlock, so dive #130 was played instead.
- DeepSeek V4.1 Flash hit OpenCode's free usage limit.
- Two early Haiku runs were misconfigured (no tools, or the wrong server).
- One manual Codex app run sat waiting at a sign-in page.

On dive #129, GPT-6.2 Sol's first attempt finished but was re-run. Both runs are reported.

## Own browser tool comparison

These runs used the user's own Chrome rather than a throwaway profile, with Krillion's saved data cleared before each run. Claude models used Claude in Chrome through Claude Code (`--harness cic`). GPT models used the Codex desktop app with its Chrome plugin, started by hand while the harness recorded (`--harness manual`), and their cost was estimated from the Codex session log's token counts at list price (`harness/rollout.py`). One run per model. The Fable 5.2 and Sonnet 5.5 runs were not recorded, so their scores are as the model reported them.

## What this can't tell you

- Two runs per model on one dive is a small sample. The middle of the table is within a few points.
- The percentile compares against that day's human players, who differ from day to day.
- Humans and models had the same 25 second clock, but a model also spends part of it reading the page and calling tools, so the clock affects models differently.
- Pages carried ads, which vary between runs.
