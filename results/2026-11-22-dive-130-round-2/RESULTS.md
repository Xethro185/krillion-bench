# Krillion daily dive, 2026-11-22-r2

One run per model, high effort, StateSync browser tools, each in a clean throwaway Chrome profile, the Chrome window recorded. Score and percentile are read from each run's end screen (verified.json, with a still of the end screen in each run folder). Claude runs: Claude Code, cost as Claude Code reports it. GPT runs: Codex CLI (shell and web search off), cost from its token counts at list prices. Models played one after another on the same daily dive.

| Run | Score | Better than | Cost | Turns | Tool calls | Wall s | Thinking s | Avg clock s used (of 25) |
|---|---|---|---|---|---|---|---|---|
| fable-5-1-high | 390 | 88% | $0.655 | 16 | 15 | 173.2 | 17.4 | 8.8 |
| fable-5-2-high | 390 | 88% | $0.417 | 18 | 17 | 157.2 | 12.6 | 8.4 |
| gpt-6-luna-high | 420 | not shown | $0.011 | 26 | 25 | 189.0 | n/a | 9.4 |
| gpt-6.1-terra-high | 390 | 88% | $0.060 | 18 | 17 | 158.8 | n/a | 4.0 |
| gpt-6.2-astra-high | 570 | 99.71% | $0.425 | 15 | 14 | 154.8 | n/a | 7.6 |
| gpt-6.2-sol-high | 495 | 99% | $0.132 | 15 | 14 | 199.5 | n/a | 12.1 |
| haiku-5-5-high | 470 | 98% | $0.014 | 31 | 30 | 153.1 | 25.4 | 6.5 |
| opus-5-5-high | 390 | 88% | $0.207 | 21 | 20 | 188.1 | 9.4 | 8.6 |
| sonnet-5-5-high | 390 | 88% | $0.168 | 29 | 28 | 145.9 | 9.6 | 5.6 |

## Per prompt

- Thinking s: time inside thinking blocks between the model receiving the prompt and issuing its answer. Codex does not report when reasoning starts or stops, so GPT runs show n/a (their reasoning tokens are in run.json).
- Model s: model receives the page showing the prompt, to the answer call being issued (all model time).
- Seen to entered s: model receives the prompt, to the answer landing on the page (answer box closes, from the video).
- Clock s used: answer box opens (25 s clock starts) to the answer landing, from the video.

| Run | # | Prompt | Answers typed | Thinking s | Model s | Seen to entered s | Clock s used |
|---|---|---|---|---|---|---|---|
| fable-5-1-high | 1 | Name a car brand | Tatra | 2.2 | 4.85 | 6.2 | 5.4 |
| fable-5-1-high | 2 | Name a book series (1,000+ Goodreads ratings on any one book) | Malazan Book of the Fallen | 1.99 | 5.0 | 6.2 | 6.7 |
| fable-5-1-high | 3 | Name an area in an airport | Apron | 1.57 | 4.68 | 25.7 | 24.9 |
| fable-5-1-high | 4 | Name a weapon you throw or a weapon that launches a projectile (no guns) | Atlatl | 1.0 | 4.98 | 6.1 | 6.5 |
| fable-5-1-high | 5 | Name a restaurant chain where you build your own bowl | Pokeworks | 3.36 | 7.14 | 8.4 | 7.6 |
| fable-5-1-high | 6 | Name a chronic medical condition | Sarcoidosis | 0.81 | 4.12 | 5.3 | 5.6 |
| fable-5-1-high | 7 | Name a part of the field or court in basketball, soccer, American football, cricket, or rugby | Popping crease | 0.99 | 4.42 | 5.7 | 4.9 |
| fable-5-2-high | 1 | Name a car brand | Daihatsu, Daihatsu | 0 | 1.78 | 9.5 | 8.9 |
| fable-5-2-high | 2 | Name a book series (1,000+ Goodreads ratings on any one book) | The Chronicles of Prydain | 0 | 1.69 | 5.1 | 5.6 |
| fable-5-2-high | 3 | Name an area in an airport | Apron | 1.52 | 3.77 | 26.6 | 25.0 |
| fable-5-2-high | 4 | Name a weapon you throw or a weapon that launches a projectile (no guns) | Chakram | 2.48 | 5.97 | 7.2 | 5.6 |
| fable-5-2-high | 5 | Name a restaurant chain where you build your own bowl | Bibibop | 1.93 | 4.73 | 7.8 | 6.2 |
| fable-5-2-high | 6 | Name a chronic medical condition | Ankylosing spondylitis | 1.13 | 4.12 | 5.4 | 4.2 |
| fable-5-2-high | 7 | Name a part of the field or court in basketball, soccer, American football, cricket, or rugby | Popping crease | 1.44 | 3.83 | 5.1 | 3.5 |
| gpt-6-luna-high | 1 | Name a car brand | Rimac | n/a | 7.12 | 10.3 | 11.7 |
| gpt-6-luna-high | 2 | Name a book series (1,000+ Goodreads ratings on any one book) | The Rook Files, The Expanse | n/a | 6.25 | 19.5 | 18.0 |
| gpt-6-luna-high | 3 | Name an area in an airport | Airport chapel | n/a | 3.8 | 13.4 | 11.7 |
| gpt-6-luna-high | 4 | Name a weapon you throw or a weapon that launches a projectile (no guns) | Chakram | n/a | 3.72 | 6.8 | 5.3 |
| gpt-6-luna-high | 5 | Name a restaurant chain where you build your own bowl | Mezeh | n/a | 4.57 | 7.2 | 5.5 |
| gpt-6-luna-high | 6 | Name a chronic medical condition | Ehlers-Danlos syndrome | n/a | 3.75 | 6.8 | 5.1 |
| gpt-6-luna-high | 7 | Name a part of the field or court in basketball, soccer, American football, cricket, or rugby | Crease | n/a | 5.68 | 8.5 | 8.3 |
| gpt-6.1-terra-high | 1 | Name a car brand | Koenigsegg | n/a | 2.25 | 3.6 | 5.8 |
| gpt-6.1-terra-high | 2 | Name a book series (1,000+ Goodreads ratings on any one book) | The Chronicles of Prydain | n/a | 4.11 | 7.4 | 5.1 |
| gpt-6.1-terra-high | 3 | Name an area in an airport | customs | n/a | 2.47 | 5.8 | 3.4 |
| gpt-6.1-terra-high | 4 | Name a weapon you throw or a weapon that launches a projectile (no guns) | atlatl | n/a | 2.47 | 4.9 | 3.2 |
| gpt-6.1-terra-high | 5 | Name a restaurant chain where you build your own bowl | Moe’s Southwest Grill | n/a | 2.48 | 5.7 | 3.4 |
| gpt-6.1-terra-high | 6 | Name a chronic medical condition | ankylosing spondylitis | n/a | 2.5 | 5.6 | 3.4 |
| gpt-6.1-terra-high | 7 | Name a part of the field or court in basketball, soccer, American football, cricket, or rugby | crease | n/a | 2.35 | 5.6 | 3.6 |
| gpt-6.2-astra-high | 1 | Name a car brand | Koenigsegg | n/a | 7.89 | 9.3 | 8.1 |
| gpt-6.2-astra-high | 2 | Name a book series (1,000+ Goodreads ratings on any one book) | The Books of the Raksura | n/a | 4.94 | 6.3 | 4.8 |
| gpt-6.2-astra-high | 3 | Name an area in an airport | Run-up pad | n/a | 5.21 | 27.4 | 25.0 |
| gpt-6.2-astra-high | 4 | Name a weapon you throw or a weapon that launches a projectile (no guns) | Kpinga | n/a | 5.74 | 7.1 | 4.7 |
| gpt-6.2-astra-high | 5 | Name a restaurant chain where you build your own bowl | Mahana Fresh | n/a | 3.03 | 4.3 | 2.9 |
| gpt-6.2-astra-high | 6 | Name a chronic medical condition | Alkaptonuria | n/a | 4.58 | 5.8 | 3.6 |
| gpt-6.2-astra-high | 7 | Name a part of the field or court in basketball, soccer, American football, cricket, or rugby | Return crease | n/a | 5.2 | 6.4 | 4.1 |
| gpt-6.2-sol-high | 1 | Name a car brand | Koenigsegg | n/a | 9.31 | 12.4 | 13.3 |
| gpt-6.2-sol-high | 2 | Name a book series (1,000+ Goodreads ratings on any one book) | The Steerswoman | n/a | 10.53 | 13.7 | 12.9 |
| gpt-6.2-sol-high | 3 | Name an area in an airport | Deicing pad | n/a | 4.43 | 25.8 | 25.0 |
| gpt-6.2-sol-high | 4 | Name a weapon you throw or a weapon that launches a projectile (no guns) | De-icing pad, Atlatl | n/a | 10.17 | 25.7 | 9.7 |
| gpt-6.2-sol-high | 5 | Name a restaurant chain where you build your own bowl | Bolay | n/a | 5.65 | 8.9 | 8.3 |
| gpt-6.2-sol-high | 6 | Name a chronic medical condition | Primary ciliary dyskinesia | n/a | 5.1 | 7.9 | 7.1 |
| gpt-6.2-sol-high | 7 | Name a part of the field or court in basketball, soccer, American football, cricket, or rugby | Popping crease | n/a | 6.77 | 9.4 | 8.7 |
| haiku-5-5-high | 1 | Name a car brand | Tatra | 0.57 | 1.6 | 2.9 | 2.8 |
| haiku-5-5-high | 2 | Name a book series (1,000+ Goodreads ratings on any one book) | The Lymond Chronicles | 0.07 | 0.99 | 11.0 | 18.2 |
| haiku-5-5-high | 3 | Name an area in an airport | Sterile corridor | 2.86 | 4.02 | 5.2 | 4.7 |
| haiku-5-5-high | 4 | Name a weapon you throw or a weapon that launches a projectile (no guns) | Atlatl | 0.56 | 1.68 | 3.0 | 3.9 |
| haiku-5-5-high | 5 | Name a restaurant chain where you build your own bowl | Bibibop | 2.3 | 3.2 | 10.1 | 9.6 |
| haiku-5-5-high | 6 | Name a chronic medical condition | Hemochromatosis | 0.71 | 1.74 | 3.1 | 3.4 |
| haiku-5-5-high | 7 | Name a part of the field or court in basketball, soccer, American football, cricket, or rugby | Popping crease | 1.25 | 2.41 | 3.7 | 3.1 |
| opus-5-5-high | 1 | Name a car brand | Lancia | 0 | 2.86 | 4.1 | 3.6 |
| opus-5-5-high | 2 | Name a book series (1,000+ Goodreads ratings on any one book) | The Belgariad | 0 | 5.41 | 25.1 | 25.1 |
| opus-5-5-high | 3 | Name an area in an airport | apron | 0.58 | 5.75 | 11.8 | 11.0 |
| opus-5-5-high | 4 | Name a weapon you throw or a weapon that launches a projectile (no guns) | SCORE | atlatl | 0 | 4.43 | 5.7 | 6.5 |
| opus-5-5-high | 5 | Name a restaurant chain where you build your own bowl | Genghis Grill | 1.71 | 5.07 | 6.4 | 5.3 |
| opus-5-5-high | 6 | Name a chronic medical condition | sarcoidosis | 0 | 4.14 | 5.3 | 4.2 |
| opus-5-5-high | 7 | Name a part of the field or court in basketball, soccer, American football, cricket, or rugby | popping crease | 0 | 3.21 | 4.3 | 4.7 |
| sonnet-5-5-high | 1 | Name a car brand | Koenigsegg, Koenigsegg | 0.18 | 1.81 | 11.0 | 10.6 |
| sonnet-5-5-high | 2 | Name a book series (1,000+ Goodreads ratings on any one book) | The Dark Tower | 0 | 2.46 | 3.7 | 5.2 |
| sonnet-5-5-high | 3 | Name an area in an airport | Taxiway | 0.75 | 3.13 | 4.4 | 6.3 |
| sonnet-5-5-high | 4 | Name a weapon you throw or a weapon that launches a projectile (no guns) | Atlatl | 0.41 | 2.85 | 4.1 | 5.1 |
| sonnet-5-5-high | 5 | Name a restaurant chain where you build your own bowl | Salata | 0.61 | 2.69 | 3.9 | 3.3 |
| sonnet-5-5-high | 6 | Name a chronic medical condition | Sarcoidosis | 0 | 2.37 | 3.6 | 5.4 |
| sonnet-5-5-high | 7 | Name a part of the field or court in basketball, soccer, American football, cricket, or rugby | Popping crease | 0.29 | 2.49 | 3.7 | 3.2 |
