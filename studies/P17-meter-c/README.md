# P22: does the gap survive without the Monte Carlo mass?

## Question

Does the meter D stay positive when the top pole mass is taken from a global fit of differential cross sections that uses no direct mass measurement (arXiv 2603.28865)?

## Why it matters

P7 read D = +0.0105 ± 0.0030 from the Monte Carlo mass and said the reading rests on how the top mass is defined. The hypothesis "the gap is only the read-out" (H2 of the programme, decision 0016) lives on that dependence. A pole mass that does not pass through the Monte Carlo mass tests it.

## Instrument

P7's, unchanged (same gates, draws and seed). Plan in [PLAN.md](PLAN.md); run with `python run.py`.

## Gates

P7's four gates (1307.3536) and a control: row A reproduces P7's D_obs.

## What it will not decide

Whether λ(M_Pl) = 0; what fills D; the correlation between the two determinations through shared LHC data.

**Renumbered 2026-12-09** (owner's decision of 2026-12-08 to renumber after the owner's P16 to P20): this study was P17 when its plan was frozen and run. The folder name and the frozen PLAN.md keep the old number; `results.json` and `programme/runs.jsonl` record it as it was. Everywhere else it is P22.
