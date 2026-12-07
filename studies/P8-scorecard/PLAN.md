# P8 plan: the scorecard of the two camps

Written 2026-12-07, after P4 to P7 closed and with P9 and P10 running (their results do not enter the bits: neither seals a row). The rule, the camps, the numbers, the ranges and the future precisions are those of [`sealed/P8-scoring-rule.md`](../../sealed/P8-scoring-rule.md), sealed in the same commit as this plan and before the run.

## 1. Computation

`run.py` applies the rule: for each camp and each allowed choice (H_D: E13 or E10), today's total (worst case) and the best case, net of the charge log₂ 15. The window likelihoods are integrated numerically (scipy, normal CDF). For E14 the factor dm/dM at the critical mass is computed with `qcd.to_msbar` (four loops, α_s 0.1180) as a symmetric difference ± 0.5 GeV around E1's 170.97 GeV.

## 2. Gates

| # | gate | source | target | tolerance | why |
|---|---|---|---|---|---|
| 1 | bits of E1 for a threshold scan landing on its centre (0.48 ⊕ 0.1, R 150 GeV) | SEED: iteration 164 (6.93 bits) | 6.93 | 0.01 | the rule as SEED applied it |
| 2 | bits of Higgs/R² inflation n_s against Planck + ACT DR6 + DESI 2025 (0.9635 ± 0.0019 vs 0.9743 ± 0.0034, R 0.2) | SEED: iteration 155 (−1.33 bits) | −1.33 | 0.01 | the same rule on a miss |

## 3. Reading (fixed now)

The camp with the larger best case is the one the sealed rows favour if their numbers land; the worst case says where each camp stands today. A difference below 1 bit is reported as no preference. Neither total above 10 bits means neither camp meets SEED's bar.
