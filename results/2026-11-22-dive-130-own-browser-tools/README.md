# Krillion dive #130: StateSync vs each lab's own browser tool

Same prompt, same dive, high effort. Scores read off each run's end screen.
Own-tool runs: Claude in Chrome (Claude Code) and ChatGPT browser use (Codex desktop app, Chrome plugin), both in the user's own Chrome with Krillion's saved data cleared before each run. One run each.
StateSync runs: clean Chrome, two runs each (scores listed, cost and time are the mean).

| Model | Browser tool | Score (better than) | Cost | Time |
|---|---|---|---|---|
| GPT-6.2 Sol | ChatGPT browser use | 545 (99.50%) | ~$0.34 | 206 s |
| GPT-6.2 Sol | StateSync | 445, 495 | $0.131 | 183 s |
| GPT-6 Luna | ChatGPT browser use | 470 (98%) | ~$0.053 | 247 s |
| GPT-6 Luna | StateSync | 470, 420 | $0.011 | 186 s |
| Haiku 5.5 | Claude in Chrome | 470 (98%) | $0.020 | 243 s |
| Haiku 5.5 | StateSync | 445, 470 | $0.015 | 150 s |
| Opus 5.5 | Claude in Chrome | 420 (94%) | $0.483 | 213 s |
| Opus 5.5 | StateSync | 420, 390 | $0.239 | 183 s |
| Fable 5.2 | Claude in Chrome | 390 (88%) | $0.956 | 251 s |
| Fable 5.2 | StateSync | 415, 390 | $0.488 | 156 s |
| Sonnet 5.5 | Claude in Chrome | 385 (85%), one prompt timed out | $0.256 | 250 s |
| Sonnet 5.5 | StateSync | 420, 390 | $0.154 | 138 s |

The Fable 5.2 and Sonnet 5.5 Claude in Chrome runs were not recorded: their scores are as the model reported them from the end screen.

ChatGPT browser use costs are estimates from the Codex session logs' token counts at list price; time is the Codex session's first to last event. The Sol and Luna videos start after prompt 1 or 2 (recording began once the run was under way).
