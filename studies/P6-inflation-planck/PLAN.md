# P6 plan: what do inflation and the Planck end do to the meter?

Written 2026-12-07, after P2, P3 and P7 closed or were validated, before any run of this study.

## 1. Questions and computation

(a) **The Planck end.** The condition λ = 0 imposed at μ_end = 1.22 × 10¹⁹ GeV (`engine.MPL`, the charter's choice) or at the reduced Planck mass 2.435 × 10¹⁸ GeV (the M_P of 1412.3811). Computed: the critical top pole mass at each end (bisection on M_t in [165, 180], 40 steps; inputs M_h 125.20, α_s 0.1180, M_W 80.3692; `matching.start`, `engine.run`, CPU, 800 steps) and its shift; D_obs (P7 row A inputs) at each end; both in budgets B = 0.0019 (shift × |dλ/dM_t| / B).

(b) **The Higgs-inflation jump.** 1412.3811 (read at L2: sections I to V verbatim) prints, as "illustrative values" for ξ = 1500, δλ = −0.008, −0.015, −0.022, −0.029 (table 1), and −0.0133 for critical Higgs inflation (ξ = 15). The jump sits near M_P/ξ; its sign as felt by the running λ depends on a function F (eq. 15) not fixed in the part read, so **both signs are computed**. Computed with `extended.run` (P2) and the jump option: D for |δλ| ∈ {0.008, 0.0133, 0.015, 0.029} at M_J = 2.435 × 10¹⁸/ξ for ξ = 15 and 1500, both signs. Reported in budgets.

## 2. Gates

| # | gate | source | target | tolerance | why |
|---|---|---|---|---|---|
| 1 | λ(M_Pl) at the reference point of 1307.3536 | 1307.3536 | −0.0143 | 0.0001 | the engine, as in P7 |
| 2 | shift of the critical top mass from 1.22 × 10¹⁹ to 2.44 × 10¹⁸ GeV | SEED: iteration 140 (`upstream/seed/docs/iterations/iter-140-report.md`: 170.81 → 170.79 GeV) | −0.02 GeV | 0.02 GeV | SEED used a cruder matching (scaling from 173.34 GeV); the shift, a difference, should survive it within its own size |

## 3. What follows (fixed now)

- If the end-point shift is below 0.25 B, the choice of the Planck end is recorded as harmless for E1/E14 and for the meter.
- If every printed |δλ| is above B, a Higgs-inflation completion makes E1/E14 conditional: they test λ(M_Pl) = 0 only if the jump is below the budget, which the paper itself does not fix ("generically lost"). This becomes the condition for SEED's node S5, stated, not computed further.
- The scalaron (R²) coupling to the Higgs was not read; it is named as open.

## 4. What this does not decide

Whether Higgs inflation is right; the sign of the jump; Planck-suppressed operators (Branchina and Messina 2013), named as a limit only.
