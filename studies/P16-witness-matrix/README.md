# P21: which next step separates the hypotheses most?

## Question

Given today's data, which next step (a reading, a calculation or a measurement) gives the most information about which hypothesis explains the gap between the critical and the measured top mass?

## Why it matters

The meter D is one number and the suspects are many: on the top mass alone, every hypothesis that supplies D looks the same. The brief of the programme (decision 0016) asks for the witness matrix (what each hypothesis predicts for each meter) and for the expected information of each next step, so that the order of work is set by bits and not by taste.

## Instrument

A Monte Carlo of the expected information gain over a closed list of eight hypotheses, with Gaussian likelihoods and the jumps of P15. Plan in [PLAN.md](PLAN.md); run with `python run.py` (all CPU threads, minutes).

## Gates

Two identities of the estimator: an oracle gains exactly the entropy of the label; an uninformative action gains nothing.

## What it will not decide

Which hypothesis is true. The numbers depend on the stated priors and future errors.

**Renumbered 2026-12-09** (owner's decision of 2026-12-08 to renumber after the owner's P16 to P20): this study was P16 when its plan was frozen and run. The folder name and the frozen PLAN.md keep the old number; `results.json` and `programme/runs.jsonl` record it as it was. Everywhere else it is P21.
