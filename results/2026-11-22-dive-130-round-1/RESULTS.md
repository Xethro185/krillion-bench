# Krillion daily dive, 2026-11-22

One run per model, high effort, StateSync browser tools, each in a clean throwaway Chrome profile, the Chrome window recorded. Score and percentile are read from each run's end screen (verified.json, with a still of the end screen in each run folder). Claude runs: Claude Code, cost as Claude Code reports it. GPT runs: Codex CLI (shell and web search off), cost from its token counts at list prices. Models played one after another on the same daily dive.

| Run | Score | Better than | Cost | Turns | Tool calls | Wall s | Thinking s | Avg clock s used (of 25) |
|---|---|---|---|---|---|---|---|---|
| fable-5-1-high | 340 | 72% | $0.525 | 21 | 20 | 168.8 | 2.4 | 5.9 |
| fable-5-2-high | 415 | 92% | $0.560 | 19 | 18 | 155.6 | 14.4 | 7.6 |
| gpt-6-luna-high | 470 | not shown | $0.012 | 25 | 24 | 182.3 | n/a | 8.8 |
| gpt-6.1-terra-high | 365 | 81% | $0.074 | 14 | 13 | 153.1 | n/a | 4.7 |
| gpt-6.2-astra-high | 520 | 99% | $0.517 | 13 | 12 | 227.2 | n/a | 13.1 |
| gpt-6.2-sol-high | 445 | 96% | $0.130 | 13 | 12 | 166.3 | n/a | 10.2 |
| haiku-5-5-high | 445 | 96% | $0.017 | 45 | 44 | 147.2 | 12.3 | 5.1 |
| opus-5-5-high | 420 | 94% | $0.271 | 24 | 23 | 177.7 | 10.3 | 7.2 |
| sonnet-5-5-high | 420 | 94% | $0.140 | 25 | 24 | 130.2 | 1.0 | 3.5 |

## Per prompt

- Thinking s: time inside thinking blocks between the model receiving the prompt and issuing its answer. Codex does not report when reasoning starts or stops, so GPT runs show n/a (their reasoning tokens are in run.json).
- Model s: model receives the page showing the prompt, to the answer call being issued (all model time).
- Seen to entered s: model receives the prompt, to the answer landing on the page (answer box closes, from the video).
- Clock s used: answer box opens (25 s clock starts) to the answer landing, from the video.

| Run | # | Prompt | Answers typed | Thinking s | Model s | Seen to entered s | Clock s used |
|---|---|---|---|---|---|---|---|
| fable-5-1-high | 1 | Name a car brand | Koenigsegg | 0 | 2.09 | 3.3 | 2.9 |
| fable-5-1-high | 2 | Name a book series (1,000+ Goodreads ratings on any one book) | The Belgariad | 0 | 2.92 | 19.1 | 18.3 |
| fable-5-1-high | 3 |  | Customs | 0 | 2.45 | 3.8 | 3.9 |
| fable-5-1-high | 4 |  | Atlatl | 0 | 2.15 | 3.3 | 5.1 |
| fable-5-1-high | 5 |  | Cava | 0 | 2.57 | 3.8 | 5.7 |
| fable-5-1-high | 6 |  | Sarcoidosis | 0 | 2.23 | 3.5 | 2.7 |
| fable-5-1-high | 7 |  | Popping crease | 0 | 2.42 | 3.8 | 2.9 |
| fable-5-2-high | 1 | Name a car brand | Daihatsu | 2.05 | 3.73 | 5.0 | 2.0 |
| fable-5-2-high | 2 | Name a book series (1,000+ Goodreads ratings on any one book) | The Chronicles of Prydain | 1.41 | 5.12 | 6.5 | 6.3 |
| fable-5-2-high | 3 | Name an area in an airport | Apron | 1.81 | 5.03 | 27.0 | 25.0 |
| fable-5-2-high | 4 | Name a weapon you throw or a weapon that launches a projectile (no guns) |  | 0 | None | 7.8 | 4.8 |
| fable-5-2-high | 5 | Name a restaurant chain where you build your own bowl |  | 0 | None | 6.8 | 7.6 |
| fable-5-2-high | 6 | Name a chronic medical condition |  | 0 | None | 4.9 | 3.2 |
| fable-5-2-high | 7 | Name a part of the field or court in basketball, soccer, American football, cricket, or rugby |  | 0 | None | 5.9 | 4.5 |
| gpt-6-luna-high | 1 | Name a car brand | Wiesmann | n/a | 4.48 | 7.2 | 8.4 |
| gpt-6-luna-high | 2 | Name a book series (1,000+ Goodreads ratings on any one book) | The Books of Babel | n/a | 4.69 | 7.7 | 7.5 |
| gpt-6-luna-high | 3 | Name an area in an airport | Pet relief area | n/a | 4.94 | 9.1 | 8.6 |
| gpt-6-luna-high | 4 | Name a weapon you throw or a weapon that launches a projectile (no guns) | Chakram, Chakram | n/a | 3.83 | 23.3 | 21.5 |
| gpt-6-luna-high | 5 | Name a restaurant chain where you build your own bowl | Mezeh | n/a | 3.82 | 6.9 | 5.2 |
| gpt-6-luna-high | 6 | Name a chronic medical condition | Ehlers-Danlos syndrome | n/a | 3.81 | 6.2 | 4.4 |
| gpt-6-luna-high | 7 | Name a part of the field or court in basketball, soccer, American football, cricket, or rugby | Popping crease | n/a | 4.83 | 7.6 | 5.8 |
| gpt-6.1-terra-high | 1 | Name a car brand | Koenigsegg | n/a | 3.49 | 4.8 | 6.0 |
| gpt-6.1-terra-high | 2 | Name a book series (1,000+ Goodreads ratings on any one book) | The Chronicles of Prydain | n/a | 2.87 | 5.8 | 4.5 |
| gpt-6.1-terra-high | 3 | Name an area in an airport | Customs | n/a | 2.81 | 5.2 | 4.1 |
| gpt-6.1-terra-high | 4 | Name a weapon you throw or a weapon that launches a projectile (no guns) | Atlatl | n/a | 2.87 | 4.2 | 4.5 |
| gpt-6.1-terra-high | 5 | Name a restaurant chain where you build your own bowl | Cava | n/a | 2.58 | 5.0 | 4.0 |
| gpt-6.1-terra-high | 6 | Name a chronic medical condition | Sarcoidosis | n/a | 3.94 | 6.5 | 5.4 |
| gpt-6.1-terra-high | 7 | Name a part of the field or court in basketball, soccer, American football, cricket, or rugby | Silly mid-off | n/a | 2.62 | 5.1 | 4.1 |
| gpt-6.2-astra-high | 1 | Name a car brand | Pagani | n/a | 8.89 | 10.2 | 9.6 |
| gpt-6.2-astra-high | 2 | Name a book series (1,000+ Goodreads ratings on any one book) | The Bartimaeus Trilogy | n/a | 17.02 | 27.3 | 25.0 |
| gpt-6.2-astra-high | 3 | Name an area in an airport | Deicing pad | n/a | 16.15 | 27.3 | 25.0 |
| gpt-6.2-astra-high | 4 | Name a weapon you throw or a weapon that launches a projectile (no guns) | Plumbata | n/a | 16.14 | 17.4 | 16.6 |
| gpt-6.2-astra-high | 5 | Name a restaurant chain where you build your own bowl | Bolay | n/a | 5.98 | 7.4 | 5.9 |
| gpt-6.2-astra-high | 6 | Name a chronic medical condition | Alkaptonuria | n/a | 3.31 | 4.7 | 2.3 |
| gpt-6.2-astra-high | 7 | Name a part of the field or court in basketball, soccer, American football, cricket, or rugby | Return crease | n/a | 8.36 | 9.6 | 7.4 |
| gpt-6.2-sol-high | 1 | Name a car brand | Daihatsu | n/a | 6.62 | 9.9 | 10.7 |
| gpt-6.2-sol-high | 2 | Name a book series (1,000+ Goodreads ratings on any one book) | The Chronicles of Prydain | n/a | 3.92 | 8.1 | 6.6 |
| gpt-6.2-sol-high | 3 | Name an area in an airport | Baggage sorting area | n/a | 5.39 | 25.8 | 25.0 |
| gpt-6.2-sol-high | 4 | Name a weapon you throw or a weapon that launches a projectile (no guns) | Atlatl | n/a | 6.36 | 9.5 | 8.7 |
| gpt-6.2-sol-high | 5 | Name a restaurant chain where you build your own bowl | Genghis Grill | n/a | 2.48 | 5.5 | 4.7 |
| gpt-6.2-sol-high | 6 | Name a chronic medical condition | Myasthenia gravis | n/a | 4.46 | 7.6 | 6.9 |
| gpt-6.2-sol-high | 7 | Name a part of the field or court in basketball, soccer, American football, cricket, or rugby | Long leg | n/a | 6.45 | 9.4 | 8.6 |
| haiku-5-5-high | 1 | Name a car brand | Tucker | 0.54 | 1.45 | 2.8 | 3.1 |
| haiku-5-5-high | 2 | Name a book series (1,000+ Goodreads ratings on any one book) | Malazan Book of the Fallen | 2.04 | 3.51 | 4.8 | 2.9 |
| haiku-5-5-high | 3 | Name an area in an airport | Sensory room | 1.27 | 3.47 | 4.8 | 4.4 |
| haiku-5-5-high | 4 | Name a weapon you throw or a weapon that launches a projectile (no guns) | Atlatl | 0.46 | 2.51 | 3.8 | 3.5 |
| haiku-5-5-high | 5 |  | Bibibop | 1.43 | 3.56 | 13.2 | 12.9 |
| haiku-5-5-high | 6 | Name a chronic medical condition | Hidradenitis suppurativa | 0.56 | 2.9 | 4.2 | 4.2 |
| haiku-5-5-high | 7 | Name a part of the field or court in basketball, soccer, American football, cricket, or rugby | Popping crease | 1.33 | 4.05 | 5.3 | 5.0 |
| opus-5-5-high | 1 | Name a car brand | Tatra | 0.3 | 3.57 | 6.4 | 5.4 |
| opus-5-5-high | 2 | Name a book series (1,000+ Goodreads ratings on any one book) | Gormenghast | 0.73 | 4.94 | 6.5 | 5.7 |
| opus-5-5-high | 3 | Name an area in an airport | Apron, Chapel | 0.3 | 3.81 | 16.2 | 15.0 |
| opus-5-5-high | 4 | Name a weapon you throw or a weapon that launches a projectile (no guns) | Atlatl | 0.16 | 3.56 | 4.8 | 3.6 |
| opus-5-5-high | 5 |  | Bibibop | 0.32 | 4.67 | 15.0 | 13.7 |
| opus-5-5-high | 6 | Name a chronic medical condition | Sarcoidosis | 0 | 3.3 | 4.7 | 3.4 |
| opus-5-5-high | 7 | Name a part of the field or court in basketball, soccer, American football, cricket, or rugby | Popping crease | 0.37 | 3.76 | 5.1 | 3.9 |
| sonnet-5-5-high | 1 | Name a car brand | Koenigsegg | 0.4 | 2.26 | 4.0 | 2.2 |
| sonnet-5-5-high | 2 | Name a book series (1,000+ Goodreads ratings on any one book) | Earthsea | 0 | 2.11 | 9.4 | 8.9 |
| sonnet-5-5-high | 3 |  | Jet bridge | 0 | 2.15 | 3.4 | 3.0 |
| sonnet-5-5-high | 4 |  | Atlatl | 0 | 1.83 | 3.1 | 2.5 |
| sonnet-5-5-high | 5 |  | Pokeworks | 0.61 | 2.43 | 3.6 | 3.1 |
| sonnet-5-5-high | 6 |  | Ankylosing spondylitis | 0 | 1.65 | 2.9 | 2.4 |
| sonnet-5-5-high | 7 |  | Popping crease | 0 | 1.55 | 2.9 | 2.4 |
