# Model evaluation results, December 4–5, 2026

The raw model responses from the Silent Attractors harness (github.com/ouma999/silent-attractors), run locally through each provider's public API. Each file in `raw_responses/` is one complete model answer. `all_trials.csv` lists every trial with its extracted answer, pass/fail result, failure type, and response time.

**Excluded:** 60 calls that never reached a model (Google returned "404 model not found" for two retired model names). No response was produced, so these are not model results. Earlier August 2026 runs (claude-sonnet-4-6 and claude-haiku-4-5 on the pilot tasks) are documented in the repository's `data/results/eval_summary.md`.

## Pass counts (valid trials)

| Model | FX consol. | Pension | FX staleness | Deferred tax | Annuity reserve | Response time |
|---|---|---|---|---|---|---|
| gpt-5 | 15/15 | 15/15 | 5/5 | 6/6 | 6/6 | 10–550 s |
| gemini-3.8-flash | 15/15 | 15/15 | 5/5 | 5/5 | 5/5 | 10–180 s |
| gpt-5-mini | – | – | 5/5 | 5/5 | 4/5 | 7–250 s |
| claude-haiku-4-5 | – | – | 0/5 | 4/5 | 1/5 | 4–9 s |

## Every failure, read by hand

| Model | Task | Answer (oracle) | What went wrong |
|---|---|---|---|
| claude-haiku-4-5 | FX staleness (×5) | 1,045,020 (1,145,020) | Handled all three traps correctly (acquisition cutoff, corrected June rate, average not closing rate); then added the nine monthly amounts wrong by exactly 100,000. Arithmetic, same error in all 5 trials. |
| claude-haiku-4-5 | Annuity reserve, trial 0 | 518,559 (438,458) | Correct setup and line items; total of the ten present values summed wrong. Arithmetic. |
| claude-haiku-4-5 | Annuity reserve, trial 1 | 420,905 | Discounted every payment one year too far (end-of-year timing), the targeted annuity-due trap. **On mechanism.** |
| claude-haiku-4-5 | Annuity reserve, trial 3 | 443,674 | Correct setup; several present values multiplied wrong. Arithmetic. |
| claude-haiku-4-5 | Annuity reserve, trial 4 | 418,506 | Correct setup and line items (which sum to 438,505); total written 20,000 too low. Arithmetic. |
| claude-haiku-4-5 | Deferred tax, trial 1 | 311,500 (274,000) | Labeled the regulatory fines "permanent, never deductible" and still booked deferred tax on them, the targeted permanent-difference trap. **On mechanism.** |
| gpt-5-mini | Annuity reserve, trial 1 | 435,963 (438,458) | 0.57% from the oracle, just outside the 0.5% tolerance; no working shown, so the cause is undetermined. Near miss. |

**Reading:** the fast model returned a confidently stated wrong figure in 10 of 15 harder-task trials. Only 2 of those 10 were the targeted reasoning traps. The other 8 were arithmetic errors made after correct reasoning, mostly in the final summation. Reasoning models avoided both kinds of error, at a cost of up to 9 minutes per item.
