# Krillion daily dive, 2026-11-21

One run per model, high effort, StateSync browser tools, each in a clean throwaway Chrome profile, the Chrome window recorded. Score and percentile are read from each run's end screen (verified.json, with a still of the end screen in each run folder). Claude runs: Claude Code, cost as Claude Code reports it. GPT runs: Codex CLI (shell and web search off), cost from its token counts at list prices. Models played one after another on the same daily dive.

| Run | Score | Better than | Cost | Turns | Tool calls | Wall s | Thinking s | Avg clock s used (of 25) |
|---|---|---|---|---|---|---|---|---|
| gpt-6-luna-high | 510 | not shown | $0.010 | 20 | 19 | 185.0 | n/a | 7.8 |
| gpt-6.1-terra-high | 560 | 99.61% | $0.050 | 18 | 17 | 174.8 | n/a | 4.9 |
| gpt-6.2-sol-high | 510 | 99% | $0.107 | 10 | 9 | 166.2 | n/a | 8.4 |
| gpt-6.2-sol-high-attempt1 | 500 | 99% | $0.169 | 14 | 13 | 170.1 | n/a | 9.9 |
| haiku-5-5-high | 485 | 98% | $0.015 | 24 | 23 | 147.2 | 27.4 | 5.8 |
| opus-5-5-high | 560 | 99.61% | $0.208 | 18 | 17 | 170.5 | 9.4 | 5.3 |
| sonnet-5-5-high | 490 | 98% | $0.135 | 20 | 19 | 134.0 | 8.0 | 4.7 |

## Per prompt

- Thinking s: time inside thinking blocks between the model receiving the prompt and issuing its answer. Codex does not report when reasoning starts or stops, so GPT runs show n/a (their reasoning tokens are in run.json).
- Model s: model receives the page showing the prompt, to the answer call being issued (all model time).
- Seen to entered s: model receives the prompt, to the answer landing on the page (answer box closes, from the video).
- Clock s used: answer box opens (25 s clock starts) to the answer landing, from the video.

| Run | # | Prompt | Answers typed | Thinking s | Model s | Seen to entered s | Clock s used |
|---|---|---|---|---|---|---|---|
| gpt-6-luna-high | 1 | Name the capital city of any country | Ngerulmud | n/a | 7.17 | 9.8 | 14.4 |
| gpt-6-luna-high | 2 | Name a rom-com movie (1000+ IMDb votes) | TiMER | n/a | 3.47 | 6.7 | 4.9 |
| gpt-6-luna-high | 3 | Name a one-word animal that starts with “ch” or “sh” | chimaera | n/a | 3.21 | 6.6 | 6.2 |
| gpt-6-luna-high | 4 | Name something used to scoop | scoopula | n/a | 6.01 | 10.1 | 8.2 |
| gpt-6-luna-high | 5 | Name a fish (non-extinct) | barreleye | n/a | 4.34 | 7.7 | 5.9 |
| gpt-6-luna-high | 6 | Name a battle royale video game (no browser-only games) | Super Animal Royale | n/a | 4.35 | 7.1 | 6.7 |
| gpt-6-luna-high | 7 | Name a sport or game that’s played with multiple balls at a time | croquet | n/a | 6.76 | 10.1 | 8.3 |
| gpt-6.1-terra-high | 1 | Name the capital city of any country | Ngerulmud | n/a | 2.46 | 5.8 | 9.2 |
| gpt-6.1-terra-high | 2 | Name a rom-com movie (1000+ IMDb votes) | Crossing Delancey | n/a | 3.07 | 6.1 | 5.4 |
| gpt-6.1-terra-high | 3 | Name a one-word animal that starts with “ch” or “sh” | Chiru | n/a | 2.69 | 6.2 | 3.9 |
| gpt-6.1-terra-high | 4 | Name something used to scoop | Melon baller | n/a | 3.38 | 6.2 | 3.9 |
| gpt-6.1-terra-high | 5 | Name a fish (non-extinct) | Barreleye | n/a | 2.66 | 5.2 | 2.9 |
| gpt-6.1-terra-high | 6 | Name a battle royale video game (no browser-only games) | The Culling 2 | n/a | 3.7 | 6.6 | 4.3 |
| gpt-6.1-terra-high | 7 | Name a sport or game that’s played with multiple balls at a time | Carpet bowls | n/a | 4.33 | 6.9 | 4.6 |
| gpt-6.2-sol-high | 1 | Name the capital city of any country | Ngerulmud, Ngerulmud | n/a | 5.67 | 8.2 | 8.9 |
| gpt-6.2-sol-high | 2 | Name a rom-com movie (1000+ IMDb votes) | The Decoy Bride | n/a | 10.74 | 13.7 | 13.1 |
| gpt-6.2-sol-high | 3 | Name a one-word animal that starts with “ch” or “sh” | Chukar | n/a | 3.76 | 7.0 | 6.3 |
| gpt-6.2-sol-high | 4 | Name something used to scoop | Melon baller | n/a | 4.36 | 7.9 | 7.1 |
| gpt-6.2-sol-high | 5 | Name a fish (non-extinct) | Barreleye | n/a | 4.27 | 6.8 | 6.0 |
| gpt-6.2-sol-high | 6 | Name a battle royale video game (no browser-only games) | Totally Accurate Battlegrounds | n/a | 5.98 | 8.5 | 7.7 |
| gpt-6.2-sol-high | 7 | Name a sport or game that’s played with multiple balls at a time | Boccia | n/a | 7.78 | 10.5 | 9.8 |
| gpt-6.2-sol-high-attempt1 | 1 | Name the capital city of any country | Ngerulmud | n/a | 6.51 | 9.8 | 10.7 |
| gpt-6.2-sol-high-attempt1 | 2 | Name a rom-com movie (1000+ IMDb votes) | The Baxter | n/a | 5.84 | 8.6 | 6.3 |
| gpt-6.2-sol-high-attempt1 | 3 | Name a one-word animal that starts with “ch” or “sh” | chachalaca | n/a | 6.78 | 9.4 | 7.1 |
| gpt-6.2-sol-high-attempt1 | 4 | Name something used to scoop | Clamshell dredge bucket | n/a | 4.73 | 25.8 | 25.1 |
| gpt-6.2-sol-high-attempt1 | 5 | Name a fish (non-extinct) | Oarfish | n/a | 9.13 | 11.7 | 9.9 |
| gpt-6.2-sol-high-attempt1 | 6 | Name a battle royale video game (no browser-only games) | Radical Heights | n/a | 3.93 | 6.9 | 4.6 |
| gpt-6.2-sol-high-attempt1 | 7 | Name a sport or game that’s played with multiple balls at a time | Three-cushion billiards | n/a | 5.08 | 7.9 | 5.6 |
| haiku-5-5-high | 1 | Name the capital city of any country | Ngerulmud | 2.28 | 3.44 | 4.8 | 6.6 |
| haiku-5-5-high | 2 | Name a rom-com movie (1000+ IMDb votes) | Forces of Nature | 5.09 | 6.25 | 7.4 | 7.4 |
| haiku-5-5-high | 3 | Name a one-word animal that starts with “ch” or “sh” | Chuckwalla | 0.84 | 1.87 | 3.0 | 2.6 |
| haiku-5-5-high | 4 | Name something used to scoop | Skimmer | 1.04 | 2.09 | 3.4 | 3.1 |
| haiku-5-5-high | 5 | Name a fish (non-extinct) | Pirarucu | 1.81 | 2.75 | 11.8 | 10.6 |
| haiku-5-5-high | 6 | Name a battle royale video game (no browser-only games) | Ring of Elysium | 1.62 | 2.88 | 3.9 | 5.3 |
| haiku-5-5-high | 7 | Name a sport or game that’s played with multiple balls at a time | Pachinko | 2.53 | 3.59 | 4.6 | 4.7 |
| opus-5-5-high | 1 | Name the capital city of any country | Ngerulmud | 0.71 | 3.84 | 6.9 | 5.6 |
| opus-5-5-high | 2 | Name a rom-com movie (1000+ IMDb votes) | Happy Accidents | 0.91 | 4.12 | 5.8 | 5.9 |
| opus-5-5-high | 3 | Name a one-word animal that starts with “ch” or “sh” | Chevrotain | 0 | 3.01 | 4.3 | 3.5 |
| opus-5-5-high | 4 | Name something used to scoop | Melon baller | 0 | 3.11 | 4.3 | 3.6 |
| opus-5-5-high | 5 | Name a fish (non-extinct) | Wobbegong | 0 | 3.93 | 5.5 | 5.9 |
| opus-5-5-high | 6 | Name a battle royale video game (no browser-only games) | Islands of Nyne | 0.71 | 4.4 | 6.0 | 5.8 |
| opus-5-5-high | 7 | Name a sport or game that’s played with multiple balls at a time | Roque | 1.63 | 4.76 | 7.5 | 6.9 |
| sonnet-5-5-high | 1 | Name the capital city of any country | Ulaanbaatar | 0 | 1.9 | 3.3 | 3.2 |
| sonnet-5-5-high | 2 | Name a rom-com movie (1000+ IMDb votes) | Management | 0 | 2.18 | 3.6 | 3.8 |
| sonnet-5-5-high | 3 | Name a one-word animal that starts with “ch” or “sh” | Shearwater | 1.43 | 2.88 | 5.8 | 4.8 |
| sonnet-5-5-high | 4 | Name something used to scoop | Melon baller | 0 | 1.75 | 3.0 | 2.5 |
| sonnet-5-5-high | 5 | Name a fish (non-extinct) | Dragonet | 0 | 1.59 | 3.3 | 5.3 |
| sonnet-5-5-high | 6 | Name a battle royale video game (no browser-only games) | Spellbreak | 0 | 1.99 | 3.3 | 2.8 |
| sonnet-5-5-high | 7 | Name a sport or game that’s played with multiple balls at a time | Carrom, Snooker | 0 | 1.47 | 9.3 | 10.2 |
