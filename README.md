# SAWM & Basira on DolphinBench

![SAWM & Basira on DolphinBench: 505 of 600 with Hermes Agent](assets/dolphinbench-card.png)

SAWM & Basira is a long-term memory API for AI agents. On [DolphinBench](https://github.com/mem0ai/dolphinbench),
Hermes Agent with GPT 5.6 Luna and Basira as its memory passed **505 of 600 tests (84.2%)**. That is the highest
published score with Hermes Agent and GPT 5.6 Luna. The gap with past.dev (490) is within noise.

This is our second complete pass. The first one passed 496 (82.7%) with a smaller automatic recall. Both are
published here in full, and the gap between them is also within noise.

We ran this ourselves, from 12 to 22 December 2026. DolphinBench did not verify it. Read the
[disclosures](#disclosures) before you cite the score.

## Results

Hermes Agent and GPT 5.6 Luna at high reasoning, judged by GPT 5.6 Sol at medium reasoning. Tests passed out of 200
for each simulated user.

| Memory | Morgan | Alex | Riley | Total (of 600) | Cost | Median test latency | Run by |
|---|---:|---:|---:|---:|---:|---:|---|
| **SAWM & Basira, second pass** | **172** | **168** | **165** | **505 (84.2%)** | $798.82 ¹ | 75.6 s | SAWM |
| SAWM & Basira, first pass | 172 | 164 | 160 | 496 (82.7%) | $781.84 ¹ | 48.9 s | SAWM |
| past.dev | 173 | 148 | 169 | 490 (81.7%) | $196.72 | 51.6 s | past.dev |
| Mem0 | 156 | 132 | 136 | 424 (70.7%) | $96.21 | 37.7 s | Mem0 (official) |
| Hindsight | 144 | 127 | 146 | 417 (69.5%) | $84.65 | 55.3 s | Mem0 (official) |
| Honcho | 144 | 120 | 147 | 411 (68.5%) | $142.85 | 44.7 s | Mem0 (official) |
| Hermes built-in | 131 | 111 | 152 | 394 (65.7%) | $61.48 | 44.4 s | Mem0 (official) |
| Supermemory | 138 | 98 | 119 | 355 (59.2%) | $345.64 | 52.7 s | Mem0 (official) |

¹ Agent model only. Basira's own processing runs on our servers and is not included. The [cost](#cost) section
explains the figure.

The official rows come from [mem0ai/dolphinbench at commit 81cb6f8](https://github.com/mem0ai/dolphinbench/tree/81cb6f8/results).
The past.dev row comes from [pastdotdev/dolphinbench-results](https://github.com/pastdotdev/dolphinbench-results).
Cost is the agent model plus memory processing, without grading, as in DolphinBench's `cost.json`.

95% Wilson interval for the second pass: 81.0% to 86.9% over the 600 tests. By user: Morgan 80.5% to 90.1%, Alex
78.3% to 88.4%, Riley 76.6% to 87.1%. For the first pass: 79.4% to 85.5%.

### Test by test

The same 600 tests are compared for each pair of systems, with Basira's second pass. "Basira only" counts the tests
that Basira passed and the other system failed. The p-value is from an exact McNemar test.

| Compared with | Basira only | Other only | p |
|---|---:|---:|---:|
| past.dev | 62 | 47 | 0.18 |
| Mem0 | 118 | 37 | < 0.0001 |
| Hindsight | 134 | 46 | < 0.0001 |
| Honcho | 128 | 34 | < 0.0001 |
| Hermes built-in | 145 | 34 | < 0.0001 |
| Supermemory | 181 | 31 | < 0.0001 |

Basira passed 15 more tests than past.dev, which is not a significant difference. Basira is ahead on Alex (168
against 148). past.dev is slightly ahead on Morgan (173 against 172) and Riley (169 against 165).

### The two passes

| | Morgan | Alex | Riley | Total |
|---|---:|---:|---:|---:|
| First pass, up to 200 memories in the automatic recall | 172 | 164 | 160 | 496 |
| Second pass, up to 320 memories in the automatic recall | 172 | 168 | 165 | 505 |

469 tests passed both times, 36 passed only in the second pass, 27 passed only in the first and 68 failed both times
(exact McNemar p = 0.31).

### Other published results

Other teams have opened self-tested Hermes submissions in
[mem0ai/dolphinbench pull requests](https://github.com/mem0ai/dolphinbench/pulls). None of them is merged yet.

| Memory | Harness | Total (of 600) |
|---|---|---:|
| AtMem routed-v4 | Hermes | 479 |
| OpenViking | Hermes | 475 |
| Kagura Memory Cloud | Hermes | 455 |
| Empirical | Hermes | 451 |

Two results used their own agents instead of Hermes: past.dev reports 520 and Graphon reports 504. They are not
comparable with the Hermes rows above.

## Setup

| Item | Setting |
|---|---|
| Benchmark | DolphinBench at commit `81cb6f8`: 3 simulated users, 13,539 history messages, 600 tests |
| Agent | Hermes Agent 0.21.0 with the DolphinBench Hermes adapter, 60 turns at most |
| Answer model | `gpt-5.6-luna`, high reasoning, through the OpenAI API |
| Judge | `gpt-5.6-sol`, medium reasoning, with the release's grader, settings and prompts, through the OpenAI API |
| Memory written | Each user message and each Hermes reply, with its date, through the public Basira API. Written once and used by both passes |
| Recall | An automatic recall before each turn, which adds up to 320 memories to the agent's context in the second pass (200 in the first pass and during ingestion), and a recall tool that the agent can call (10 results per call) |
| Basira | The production cloud API at `basira-api.sawm.io`, shared with other users during the runs |

## Cost

For the second pass, the agent model cost $798.82 in all: $725.67 for ingestion and $73.15 for the 600 tests ($0.122
per test). The first pass cost $56.16 for its 600 tests, on the same ingestion. Ingestion was run and paid once.
Grading is not counted, as in the other rows.

Ingestion is 91% of the cost. During ingestion, Hermes replies to each of the 13,539 history messages, and the
automatic recall adds a large memory context to each of those turns. This setting is what the score was measured
with. A smaller recall during ingestion would cost less, but we did not measure it.

| User | Ingestion | Tests, first pass | Tests, second pass | Median latency, first pass | Median latency, second pass |
|---|---:|---:|---:|---:|---:|
| Morgan | $74.27 | $19.03 | $24.24 | 42.4 s | 67.4 s |
| Alex | $294.58 | $17.86 | $21.77 | 48.0 s | 75.5 s |
| Riley | $356.82 | $19.27 | $27.15 | 56.2 s | 85.6 s |

Tests took longer in the second pass. The automatic recall was larger and usually needed two requests, and up to five
groups of tests ran at the same time.

Earlier attempts that were stopped before the end are not included.

## Disclosures

Both passes:

- **This is a self-run result.** DolphinBench did not verify it.
- **This is not a held-out result.** We read failed tests during the first pass and before the second. Basira's
  production service was updated several times during this work. Some of those updates were designed after we read
  failures. No update contains a rule for a specific test, and each one applies to every memory on the service.
- **Three Morgan tests cannot pass as released** (085, 130 and 136, see
  [mem0ai/dolphinbench#17](https://github.com/mem0ai/dolphinbench/issues/17)). They count as failures here, as in
  every row.
- **Hermes waited longer for recall.** Hermes stops waiting for a memory plugin's automatic recall after 8 seconds.
  We raised this limit to 190 seconds, because recall on our shared service often took longer than 8 seconds.
- **Tests for the three users ran at the same time** on the shared production service, so latencies are not those of a
  dedicated deployment.
- **The models were reached through the OpenAI API.** The official runs reached the agent model and the judge through
  Azure.

Second pass (505), 22 December 2026:

- **We chose the larger recall after reading the failures of the first pass.** In the first pass, our Hermes plugin
  read only the first page of the automatic recall (200 memories). In the second pass it read all of it (up to 320).
- **We tried this setting on failures first.** Before the second pass, we replayed 39 failed tests of the first pass
  with the larger recall. That replay is not counted. The second pass then ran all 600 tests once, passes and failures
  alike.
- **The larger recall is not the only difference.** All of Alex's tests and Morgan's tests 001 to 133 ran on a newer
  service version than in the first pass. We cannot assign the change in score to one cause.
- **The service was updated twice during the last tests of Riley.** The second update returned a large recall in one
  page instead of two, with the same memories in the same order. The last 22 graded tests of Riley finished after it.
- **Eleven tests were started twice.** They were in progress when the test computer ran out of memory at the start of
  the pass. They had produced no answer and no grade.
- **Four tests got no automatic recall** (Alex 048, Riley 189, 195 and 199), because the connection was cut during the
  transfer. The agent used the recall tool instead. All four passed. Six other tests got only the first 200 memories
  (Alex 117 and 179, Morgan 045, Riley 080, 139 and 140). We did not run any of them again.
- **The pass was paused** for the nightly maintenance of our service and for the second update. The latency of the
  tests that were in progress includes the pause (Morgan 061, 103 and 152, Riley 146 and 184).

First pass (496), 12 to 21 December 2026:

- **Riley was run twice.** After 43 tests (33 passed), we read Riley's failures, set those tests aside and deployed a
  recall ranking fix. Then all 200 tests were run again, once. On the same 43 tests, the second run passed 35.
- **Alex has partial reruns.** After service updates, tests 001 to 026 were run a third time and tests 027 to 048 a
  second time. Each rerun covered the whole block, passes and failures alike. The earlier series passed 20 of 26 and
  37 of 48. Two saved answers (035 and 094) were graded again without a new run, after a fix to how the adapter
  matched app calls to the agent's tool calls.
- **Morgan ran on two service versions.** Tests 001 to 133 ran on one version and tests 134 to 200 on the next. An
  earlier full Morgan run, on 12 December 2026 with older settings, passed 175. We report 172 because it used the
  same settings as Alex and Riley.

## Files

| Path | Content |
|---|---|
| `results/morgan.csv`, `results/alex.csv`, `results/riley.csv` | Second pass, for each test: passed or not, checks passed, latency and agent cost |
| `results/summary.json` | Second pass: scores, intervals, cost, latency and the paired comparisons |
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
