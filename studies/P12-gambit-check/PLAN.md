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

## Amendment 1, 2026-12-08 (attempt 2, decision 0011; before the second run)

1. Attempt 1's files are archived unedited in `attempt-1/`. Gate 3 failed there (9.78 against 9.146 ± 0.3) and did not converge (0.004 against 0.003). Gate 2 passed (0.0240).
2. **Setup change, the only one.** The Standard Model couplings `matching.start(M_t, 125.09, 0.1185, 80.384)` are run from M_t down to m_Z = 91.1876 GeV with RK4 in t = ln μ² on `sm.beta` at three loops (400 steps). At m_Z the singlet's couplings are set to λ_hS = 0.5 and λ_s = 0. `extended.run` then starts from m_Z with the singlet on (M_S = m_Z), up to `engine.MPL`.
3. **Check, part of "may be read".** Running the Standard Model back up from m_Z to M_t with `extended.run` (no resident) must return `matching.start` within 10⁻⁸ in every coupling.
4. Gate 1 (the calibration of M_t) is unchanged, so its value is known from attempt 1 (173.97 GeV). Gates 2 and 3, their targets, their tolerances and the convergence rule are unchanged.
5. **Chosen after seeing attempt 1:** the choice of this cause out of the two named, because it is the one that needs no new source. Its likely effect is unknown in sign for gate 3. It raises λ_hS at M_t a little and makes λ_s non-zero there, so it strengthens the singlet's push on λ; gate 2 can move by an amount of order 10⁻³.

## Amendment 2, 2026-12-08 (attempt 3, decision 0012; before the third run)

1. Attempt 2 is archived unedited in `attempt-2/`. Gate 2 passed there (0.0270); gate 3 failed (9.51 against 9.146 ± 0.3) and did not converge (0.004 against 0.003).
2. **Running.** The setup of amendment 1 is kept: the singlet starts at m_Z and the Standard Model is run down from M_t. The singlet now runs at two loops: `extended.run(..., singlet_loops=2)`, terms from decision 0012. The Standard Model stays at three loops.
3. **Location of the minimum (gate 3).** Take the grid minimum μ_g of the full run. Then run a golden-section search on log₁₀ μ in [log₁₀ μ_g − 1, log₁₀ μ_g + 1], with λ(μ) from `extended.run` ending at μ (same step count), 40 iterations. Gate 2 is λ at the located minimum; gate 3 is its log₁₀ μ. Convergence: both are recomputed with 4000 steps, under the unchanged 1 % rule.
4. Gate 1 is unchanged (the SM is unaffected; 173.97 GeV is known). Targets and tolerances are unchanged.
5. **Chosen after seeing attempts 1 and 2:** both changes. Their expected effect is not computed before the run. Two-loop singlet terms are suppressed by K ≈ 6 × 10⁻³ relative to one loop, but λ_hS = 0.5 is large; the sign of the effect on gate 3 is not known.
