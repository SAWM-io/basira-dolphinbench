# SAWM & Basira on DolphinBench

![SAWM & Basira on DolphinBench: 496 of 600 with Hermes Agent](assets/dolphinbench-card.png)

SAWM & Basira is a long-term memory API for AI agents. On [DolphinBench](https://github.com/mem0ai/dolphinbench),
Hermes Agent with GPT 5.6 Luna and Basira as its memory passed **496 of 600 tests (82.7%)**. That is the highest
published score with Hermes Agent and GPT 5.6 Luna. The gap with past.dev (490) is within noise.

We ran this ourselves, from 12 to 21 December 2026. DolphinBench did not verify it. Read the
[disclosures](#disclosures) before you cite the score.

## Results

Hermes Agent and GPT 5.6 Luna at high reasoning, judged by GPT 5.6 Sol at medium reasoning. Tests passed out of 200
for each simulated user.

| Memory | Morgan | Alex | Riley | Total (of 600) | Cost | Median test latency | Run by |
|---|---:|---:|---:|---:|---:|---:|---|
| **SAWM & Basira** | **172** | **164** | **160** | **496 (82.7%)** | $781.84 ¹ | 48.9 s | SAWM |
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

95% Wilson interval for Basira: 79.4% to 85.5% over the 600 tests. By user: Morgan 80.5% to 90.1%, Alex 76.1% to
86.7%, Riley 73.9% to 85.0%.

### Test by test

The same 600 tests are compared for each pair of systems. "Basira only" counts the tests that Basira passed and the
other system failed. The p-value is from an exact McNemar test.

| Compared with | Basira only | Other only | p |
|---|---:|---:|---:|
| past.dev | 57 | 51 | 0.63 |
| Mem0 | 113 | 41 | < 0.0001 |
| Hindsight | 124 | 45 | < 0.0001 |
| Honcho | 125 | 40 | < 0.0001 |
| Hermes built-in | 139 | 37 | < 0.0001 |
| Supermemory | 177 | 36 | < 0.0001 |

Basira and past.dev are level overall. Basira is ahead on Alex, which is the hardest user for every system (164
against 148). past.dev is ahead on Riley (169 against 160).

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
| Memory written | Each user message and each Hermes reply, with its date, through the public Basira API |
| Recall | An automatic recall before each turn, which adds up to 200 memories to the agent's context, and a recall tool that the agent can call (10 results per call) |
| Basira | The production cloud API at `basira-api.sawm.io`, shared with other users during the runs |

## Cost

The agent model cost $781.84 in all: $725.67 for ingestion and $56.16 for the 600 tests ($0.094 per test). Grading
cost $6.38 more and is not counted, as in the other rows.

Ingestion is 93% of the cost. During ingestion, Hermes replies to each of the 13,539 history messages, and the
automatic recall adds a large memory context to each of those turns. This setting is what the score was measured
with. A smaller recall would cost less, but we did not measure it.

| User | Ingestion | Tests | Median test latency |
|---|---:|---:|---:|
| Morgan | $74.27 | $19.03 | 42.4 s |
| Alex | $294.58 | $17.86 | 48.0 s |
| Riley | $356.82 | $19.27 | 56.2 s |

Earlier attempts that were stopped before the end are not included.

## Disclosures

- **This is a self-run result.** DolphinBench did not verify it.
- **This is not a held-out result.** We read failed tests during the runs. Basira's production service was updated
  several times while the runs were going on. Some of those updates were designed after we read failures. No update
  contains a rule for a specific test, and each one applies to every memory on the service.
- **Riley was run twice.** After 43 tests (33 passed), we read Riley's failures, set those tests aside and deployed a
  recall ranking fix. Then all 200 tests were run again, once. On the same 43 tests, the second run passed 35.
- **Alex has partial reruns.** After service updates, tests 001 to 026 were run a third time and tests 027 to 048 a
  second time. Each rerun covered the whole block, passes and failures alike. The earlier series passed 20 of 26 and
  37 of 48. Two saved answers (035 and 094) were graded again without a new run, after a fix to how the adapter
  matched app calls to the agent's tool calls.
- **Morgan ran on two service versions.** Tests 001 to 133 ran on one version and tests 134 to 200 on the next. An
  earlier full Morgan run, on 12 December 2026 with older settings, passed 175. We report 172 because it used the
  same settings as Alex and Riley.
- **Three Morgan tests cannot pass as released** (085, 130 and 136, see
  [mem0ai/dolphinbench#17](https://github.com/mem0ai/dolphinbench/issues/17)). They count as failures here, as in
  every row.
- **Hermes waited longer for recall.** Hermes stops waiting for a memory plugin's automatic recall after 8 seconds.
  We raised this limit to 190 seconds, because recall on our shared service often took longer than 8 seconds.
- **The three users ran at the same time** on the shared production service, so latencies are not those of a
  dedicated deployment.
- **The models were reached through the OpenAI API.** The official runs reached the agent model and the judge through
  Azure.

## Files

| Path | Content |
|---|---|
| `results/morgan.csv`, `results/alex.csv`, `results/riley.csv` | For each test: passed or not, checks passed, latency and agent cost |
| `results/summary.json` | Scores, intervals, cost, latency and the paired comparisons |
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
