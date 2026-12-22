# SAWM & Basira on DolphinBench

![SAWM & Basira on DolphinBench: 505 of 600 with Hermes Agent](assets/dolphinbench-card.png)

SAWM & Basira is a long-term memory API for AI agents. On [DolphinBench](https://github.com/mem0ai/dolphinbench),
Hermes Agent with GPT 5.6 Luna and Basira as its memory passed **505 of 600 tests (84.2%)**. That is the highest
published score with Hermes Agent and GPT 5.6 Luna.

## Results

Hermes Agent and GPT 5.6 Luna at high reasoning, judged by GPT 5.6 Sol at medium reasoning. Tests passed out of 200
for each simulated user.

| Memory | Morgan | Alex | Riley | Total (of 600) | Cost | Median test latency | Run by |
|---|---:|---:|---:|---:|---:|---:|---|
| **SAWM & Basira** | **172** | **168** | **165** | **505 (84.2%)** | $187.54 ¹ | 75.6 s | SAWM |
| past.dev | 173 | 148 | 169 | 490 (81.7%) | $196.72 | 51.6 s | past.dev |
| Mem0 | 156 | 132 | 136 | 424 (70.7%) | $96.21 | 37.7 s | Mem0 (official) |
| Hindsight | 144 | 127 | 146 | 417 (69.5%) | $84.65 | 55.3 s | Mem0 (official) |
| Honcho | 144 | 120 | 147 | 411 (68.5%) | $142.85 | 44.7 s | Mem0 (official) |
| Hermes built-in | 131 | 111 | 152 | 394 (65.7%) | $61.48 | 44.4 s | Mem0 (official) |
| Supermemory | 138 | 98 | 119 | 355 (59.2%) | $345.64 | 52.7 s | Mem0 (official) |

¹ Agent model only, see [cost](#cost).

The official rows come from [mem0ai/dolphinbench at commit 81cb6f8](https://github.com/mem0ai/dolphinbench/tree/81cb6f8/results).
The past.dev row comes from [pastdotdev/dolphinbench-results](https://github.com/pastdotdev/dolphinbench-results).
Cost is the agent model plus memory processing, without grading, as in DolphinBench's `cost.json`.

Three Morgan tests cannot pass as released (085, 130 and 136, see
[mem0ai/dolphinbench#17](https://github.com/mem0ai/dolphinbench/issues/17)). They count as failures in every row.

### Test by test

The same 600 tests, compared for each pair of systems. "Basira only" counts the tests that Basira passed and the other
system failed.

| Compared with | Basira only | Other only | Difference |
|---|---:|---:|---:|
| past.dev | 62 | 47 | +15 |
| Mem0 | 118 | 37 | +81 |
| Hindsight | 134 | 46 | +88 |
| Honcho | 128 | 34 | +94 |
| Hermes built-in | 145 | 34 | +111 |
| Supermemory | 181 | 31 | +150 |

### The two passes

Our two complete passes of the 600 tests, on the same stored memory. The results above are from the second pass.

| | Morgan | Alex | Riley | Total |
|---|---:|---:|---:|---:|
| First pass, up to 200 memories in the automatic recall | 172 | 164 | 160 | 496 (82.7%) |
| Second pass, up to 320 memories in the automatic recall | 172 | 168 | 165 | 505 (84.2%) |

### Other published results

Other teams have opened Hermes submissions in
[mem0ai/dolphinbench pull requests](https://github.com/mem0ai/dolphinbench/pulls).

| Memory | Harness | Total (of 600) |
|---|---|---:|
| AtMem routed-v4 | Hermes | 479 |
| OpenViking | Hermes | 475 |
| Kagura Memory Cloud | Hermes | 455 |
| Empirical | Hermes | 451 |

Two results used their own agents instead of Hermes: past.dev reports 520 and Graphon reports 504.

## Setup

| Item | Setting |
|---|---|
| Benchmark | DolphinBench at commit `81cb6f8`: 3 simulated users, 13,539 history messages, 600 tests |
| Agent | Hermes Agent 0.21.0 with the DolphinBench Hermes adapter, 60 turns at most |
| Answer model | `gpt-5.6-luna`, high reasoning, through the OpenAI API |
| Judge | `gpt-5.6-sol`, medium reasoning, with the release's grader, settings and prompts, through the OpenAI API |
| Memory written | Each user message and each Hermes reply, with its date, through the public Basira API. Written once and used by both passes |
| Recall | An automatic recall before each turn, which adds up to 320 memories to the agent's context in the second pass (200 in the first pass and during ingestion), and a recall tool that the agent can call (10 results per call). Hermes waits up to 190 seconds for the automatic recall |
| Basira | The production cloud API at `basira-api.sawm.io` |
| Dates | 12 to 22 December 2026 |

## Cost

The agent model cost $187.54: $170.47 for ingestion and $17.07 for the 600 tests ($0.028 per test). During ingestion,
Hermes replies to each of the 13,539 history messages. Ingestion was run once for both passes. Basira's own
processing runs on our servers and is not included.

These figures price the recorded tokens at OpenAI's list price for `gpt-5.6-luna`, per million tokens: $0.20 input,
$0.02 cached input, $0.25 cache write and $1.20 output.

| User | Ingestion | Tests, first pass | Tests, second pass | Median latency, first pass | Median latency, second pass |
|---|---:|---:|---:|---:|---:|
| Morgan | $17.00 | $4.44 | $5.69 | 42.4 s | 67.4 s |
| Alex | $69.33 | $4.11 | $5.03 | 48.0 s | 75.5 s |
| Riley | $84.14 | $4.49 | $6.35 | 56.2 s | 85.6 s |

## Files

| Path | Content |
|---|---|
| `results/morgan.csv`, `results/alex.csv`, `results/riley.csv` | Second pass, for each test: passed or not, checks passed, wall-clock latency and agent cost |
| `results/summary.json` | Second pass: scores, cost, latency and the paired comparisons |
| `results/first-pass/` | The same files for the first pass |
| `comparison/*.json` | The pass or fail of each test for the other systems, copied from their public records |
| `scripts/rescore.py` | Recounts every score and comparison from these files, without network or model calls |
| `charts/charts.py` | Draws the card from `results/summary.json` |

Check the numbers:

```bash
python3 scripts/rescore.py
```

The complete run records hold every conversation, app call and judge answer. We can share them with the
DolphinBench maintainers for review.

## License

MIT for the files that we wrote. The `comparison/` files restate public results from the sources named in each file.
