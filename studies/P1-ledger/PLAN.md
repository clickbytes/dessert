# P1 plan: the ledger, version 1

Written 2026-12-07, after P3, P4, P5 and P6 closed, while P9 and P10 were running. P1 computes nothing new; it assembles.

## 1. What is built

`data/ledger.csv`, one row per resident of CHARTER.md section 4, columns: fact, resident, mass, transfer (to λ(M_Pl), in B = 0.0019 where possible), tag, source, who sees it. `run.py` reads the `results.json` of the closed studies (P3, P4, P5, P6, P10 if closed) and fills the transfers from them; rows that no study computed carry the charter's text with a [cited, Ln] or [arithmetic] tag, or **[open]** where neither exists.

## 2. Rule (the only "gate")

- No row may carry [memory]. A row whose only support would be memory is written as [open].
- A number taken from a study is copied from its `results.json` by the script, never typed in.
- The run records zero gates; `read` is true if every study it reads has `read = true`.

## 3. What this does not decide

Which resident exists. The ledger says what each would do to the meter.
