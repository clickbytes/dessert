# P12 plan: the GAMBIT gates with the convention fixed

Written 2026-12-07, after decision 0010, before any run of this study.

## 1. Setup (as in P2's frozen plan of attempt 1, section 2, unchanged except for the convention)

- Inputs: `matching.start(M_t, 125.09, 0.1185, 80.384)`. M_h and α_s are 1705.07931's nuisance values.
- The singlet is present from M_t upward with λ_hS = 0.5 and λ_s = 0. The point is m_S = 1.3 TeV, λ_hS = 0.5 (1705.07931 §4.4). The run ends at `engine.MPL`, with 2000 steps and a convergence check at 4000.
- The convention: GAMBIT's λ_h = 2λ (decision 0010; 1806.11281 eq. 1, L3). GAMBIT's portal ½λ_hS S²|H|² and its ¼λ_S S⁴ are the house ones (1705.07931 eq. 1, L3), so only the Higgs quartic is halved.

## 2. Gates (targets = P2 attempt 1's, halved where they are values of λ_h; tolerances unchanged)

| # | gate | target | tolerance | status before the run |
|---|---|---|---|---|
| 1 | GAMBIT-0: the M_t at which the SM's smallest λ is −0.037631/2 | 173.34 GeV | 6.84 GeV (3σ of GAMBIT's prior) | **known to pass**: the diagnostic of decision 0010 (α_s 0.1181) gave 173.81 GeV. This is a calibration, not a test. |
| 2 | GAMBIT-λ: smallest λ at the point, with the M_t of gate 1 | 0.0522133/2 = 0.02610665 | 0.005 (two loops against one; MS-bar vs pole m_S) | not computed |
| 3 | GAMBIT-μ: log₁₀ of the scale of that minimum (GeV) | 9.146 (the scale does not depend on the convention) | 0.3 | not computed |

**Reported, not a gate:** the scale of the SM minimum at the calibrated M_t, against 2.514 × 10¹⁷ GeV. It was used in decision 0010 to fix the convention, so it cannot also test it. Also reported: GAMBIT's best fit (λ_hS 6.5 × 10⁻⁴) against −0.0375935/2.

## 3. Decision rule

Gates 2 and 3 pass → the instrument reproduces GAMBIT's singlet point, and P2's validation gains a second, independent source. Either fails → reported as is. No tolerance moves after the run. The first attempt of these gates was a lesson: a failure here would point to the one-loop singlet against GAMBIT's two loops, or to λ_hS being taken at M_t instead of m_Z, and the report must say so without a rerun.
