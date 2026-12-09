# P23: is there a condition near the Planck scale other than λ = 0?

## Question

Does a two-term relation among the five Standard Model couplings, from a grammar fixed in advance, hold across 10¹⁷ to 1.22 × 10¹⁹ GeV for one top mass, and is that the measured top mass more often than the grammar's coverage allows by chance?

## Why it matters

FOUNDATION is one condition, λ = 0. If a second one existed, it would be a second meter and could predict a number. Searching formulas is the classic trap ("any number is a seed", SEED `docs/seed-function.md`); this study is the form of the search that can fail: the top mass is hidden and predicted, and the null is the coverage of all predictions.

## Instrument

The Standard Model engine (three loops) on a grid of hidden top masses; 44,480 relations; all CPU threads. Plan in [PLAN.md](PLAN.md); run with `python run.py`. Every invariant prediction is written to `predictions.csv`.

## Gates

λ = 0 must be found; its root at the Planck mass must reproduce E1 (170.97 GeV); the fake universes must reproduce the coverage.

## What it will not decide

Relations among masses and mixings (space B); relations with three or more terms; whether a relation has a mechanism.

**Renumbered 2026-12-09** (owner's decision of 2026-12-08 to renumber after the owner's P16 to P20): this study was P18 when its plan was frozen and run. The folder name and the frozen PLAN.md keep the old number; `results.json` and `programme/runs.jsonl` record it as it was. Everywhere else it is P23.
