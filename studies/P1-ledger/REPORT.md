# P1 report: ledger version 1

Plan frozen at `78848f57a9d6`. `run.py` wrote [`data/ledger.csv`](../../data/ledger.csv) (12 rows) and copied every computed number from the `results.json` of P3, P4, P5, P6 and P10. All of those studies are readable (`read = true`). There are no gates (plan, section 2).

## What changed from version 0 (CHARTER section 4)

| row | v0 | v1 |
|---|---|---|
| seesaw | arithmetic, one neutrino | [computed]: \|D\| > B above 10^13.79 GeV (one) and 10^13.48 GeV (three); always negative |
| thermal Z2 singlet | "excluded by a factor near 20 (arithmetic, to be checked in P4)" | [computed]: at least 22.4 (19.6 to 25.6), or it overcloses above ~700 GeV |
| Higgs inflation | 4 to 15 B | [computed] 3.8 to 14.9 B, sign not fixed |
| axion / SMASH | "free jump" | F1 fixes δ(m_ρ) at 0.0112 to 0.0116 below Λ_I; F2 cannot be met (P10) |
| new: singlet with a vacuum value | — | fills D_obs at λ_hS ≈ 0.053 to 0.073 at any mass (P3) |
| new: a pure jump | — | fills D_obs with δλ ≈ 0.006 to 0.014 (P3) |
| scalaron | not read | still **[open]** |

## Reading

- Only two kinds of resident can fill D_obs ≈ +0.010: something that adds a positive tree-level jump (a singlet with a vacuum value, a SMASH-like threshold, possibly Higgs inflation's jump with the right sign), or a thermal singlet, which is excluded.
- No row fixes a mass.

## Not shown

The scalaron row. Rows tagged [arithmetic] on L2 notes are not raised to L3.
