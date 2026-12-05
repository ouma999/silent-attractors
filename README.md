# Silent Attractors: Adversarial Task Design for Detecting Latent Reasoning Failures

Code, pilot tasks and paper for **Silent Attractors**, a method for building evaluation tasks that catch a specific, costly failure of automated reasoning systems: a confident answer produced by a familiar professional shortcut that the facts of the problem do not support.

The focus is financial and regulatory reporting (pension accounting under ASC 715, foreign currency consolidation under ASC 830), where a plausible-but-wrong number carries real cost.

## What's here

- **Task construction method.** Each task is validated with two reference solutions: an oracle that must pass, and a "naive reflex" solution built from the most common professional shortcut, which must fail by a wide margin.
- **Nine-family failure taxonomy.** Reflex override, heuristic substitution, distractor injection, evidence synthesis gap, assumption violation, weak-signal fusion, exhaustive coverage failure, temporal coupling, staleness error.
- **Evaluation harness.** Task loader, multi-provider model runner (Anthropic, OpenAI, Gemini, plus an offline mock), numeric verifier, failure-family tagger, and Wilson-interval statistics with figures.
- **Two pilot tasks** with multi-file source material (SQLite extract plus spreadsheet or PDF memo). All companies, people and numbers are fictional.
- **Results to date** in [`data/results/eval_summary.md`](data/results/eval_summary.md).
- **Paper draft** in [`paper/`](paper/).

## Results so far

| Model | FX consol. | Pension | FX staleness | Deferred tax | Annuity reserve |
|---|---|---|---|---|---|
| claude-sonnet-4-6 | 60/60 | 58/60 | – | – | – |
| gpt-5 | 15/15 | 15/15 | 5/5 | 5/5 | 5/5 |
| gemini-3.8-flash | 15/15 | 15/15 | 5/5 | 5/5 | 5/5 |
| gpt-5-mini | – | – | 5/5 | 5/5 | 4/5 |
| claude-haiku-4-5 | 3/5 | 3/5 | 0/5 | 4/5 | 1/5 |

Reasoning models pass 44 of 45 trials on the three harder tasks, but take minutes per item on the annuity reserve (gpt-5: 184–550 s). claude-haiku-4-5 answers in 4–9 s and passes 5 of 15 (Fisher exact p < 1e-6). Reading every failure, only 2 of Haiku's 10 misses were the targeted traps; 8 were arithmetic errors after correct reasoning (e.g., all five staleness trials handled every trap, then mis-summed by exactly 100,000). Reliability on these tasks tracks reasoning effort. Details in the paper and `data/results/eval_summary.md`.

## Repository layout

```
data/
  tasks/
    demo_pension_restatement/   task.toml, instruction.md, solution/, tests/, environment/data/
    demo_fx_consolidation/      same structure
  results/                      raw responses, scored results, CSVs, eval_summary.md
src/
  task_loader.py     parses task.toml + instruction.md
  model_runner.py    Anthropic / OpenAI / Gemini / Mock clients
  verifier.py        extracts and scores the FINAL ANSWER line
  failure_tagger.py  aggregates results by failure family
  stats_report.py    Wilson CIs, CSV tables, PNG figures
  run_pipeline.py    runs everything end to end
paper/
  main.tex, references.bib
```

## Setup and usage

```bash
pip install -r requirements.txt

cd src
python3 run_pipeline.py --provider mock                  # smoke test, no API key needed

export ANTHROPIC_API_KEY=...
python3 run_pipeline.py --provider anthropic --model claude-sonnet-4-6 --trials 15

export OPENAI_API_KEY=...
python3 run_pipeline.py --provider openai --trials 15

export GOOGLE_API_KEY=...
python3 run_pipeline.py --provider gemini --trials 15
```

Set API keys only in your own shell. `--trials N` runs each (task, model) pair N times. A single completion says little about reliability.

Each run writes raw responses to `data/results/`, `scored_results.json`, `pass_rate_by_*.csv`, and figures in `figures/`.

## Adding a task

```
data/tasks/<task_id>/
  task.toml            id, domain, difficulty, failure_family, oracle answer, tolerance
  instruction.md       the prompt, ending in a parseable "FINAL ANSWER: <n>" line
  solution/solve.py    solve() = oracle; naive_reflex_solve() = the trap answer
  solution/build_*.py  optional generators for environment/data/
  tests/test_outputs.py  asserts the oracle passes and the naive solution fails
  environment/data/    optional source artifacts (db, xlsx, pdf)
```

Use only original or fictionalized content. The harness currently sends `instruction.md` as a single prompt. Giving models file and code access to `environment/data/` (an agentic loop) is the main planned extension. Non-numeric answers need an extension to `verifier.py`.

## Continuous integration

GitHub Actions runs each task's tests on every push. On August 9, 2026 the pension oracle was deliberately broken on a throwaway branch to confirm that CI fails on a real regression. It did, and the branch was deleted.

## Roadmap

- Expand to 30 to 50 tasks across more failure families and domains.
- Evaluate more model families (OpenAI, Google) at n ≥ 15 per task.
- Tier-tagged scoring (oracle / naive / partial / sign error) instead of pass/fail only.
- Agentic, tool-using evaluation mode.

## Citation

```
Otieno, P. O. (2026). Silent Attractors: Adversarial Task Design for Detecting
Latent Reasoning Failures in Frontier Language Models.
```
