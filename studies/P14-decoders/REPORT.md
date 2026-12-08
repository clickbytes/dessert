# P14 report: which decoder hides the 1.6 GeV?

Run 2026-12-08 after the plan was frozen (`PLAN.md`, sha256 `1bc6affe…`, commit 25766fe). Every computed number is in `output.txt` (from `run.py`); every literature number names its source. Gate G0 passed: λ(M_Pl) = −0.01060 at the measured point.

## The gap

| Form of FOUNDATION | Top mass needed |
| --- | --- |
| end point, λ(1.22 × 10¹⁹ GeV) = 0 | 170.81 GeV |
| tangency, min λ = 0 (invariant under the end scale) | 170.78 GeV (the measured trajectory has its minimum at 3.7 × 10¹⁷ GeV; the touching point of the tangent trajectory is not printed by this run) |
| measured | 172.57 ± 0.29 GeV (PDG 2024, direct) |

The two forms agree to 0.03 GeV because the measured trajectory is flat near its minimum. Measured λ crosses zero at 3.8 × 10¹⁰ GeV.

## Verdict by branch

| Branch | Result | Kill criterion | Verdict |
| --- | --- | --- | --- |
| **S1 read-out** | definitions: direct 172.57 ± 0.29; pole from cross section 172.4 ± 0.7; MS-bar from cross section 162.5 +2.1 −1.5 (PDG 2024). Monte Carlo-to-pole interpretation "hard to quantify" (PDG); renormalon ≈ 110 MeV plus ≈ 300 MeV from five loops and beyond (1605.03609). E14 (161.44 ± 0.29) vs 162.5: 0.6σ. | spread + interpretation < 0.5 GeV → cannot close alone | **Partial.** Up to ≈ 0.5 GeV of the 1.8 GeV; cannot close it alone. Threshold-scan forecast: if m_t(m_t) stays at 162.5, E14 is excluded at ≈ 3.4σ (σ ≈ 0.31 GeV, my arithmetic). |
| **S2.1 desert, tangency** | a step must come below 3.8 × 10¹⁰ GeV and be h = 0.0109 high (additive model) | positive contribution above the instability scale, or negative | scalaron (above 3 × 10¹³) and heavy right-handed neutrinos **killed**; thresholds below 4 × 10¹⁰ GeV **alive** |
| S2.1.2 noise | random histories passing: end point 8.8 %, tangency 5.6 % | — | the invariant form sharpens the meter only **× 1.6** |
| **S2.2 singlet ~1 TeV** | needs \|sin θ\| = 0.037 (0.075 at 500 GeV, 0.012 at 3 TeV) | excluded by Higgs couplings | **alive**: global fits allow \|sin θ\| < 0.22 (2307.01615) |
| **S2.3.1 SMASH quark** | KSVZ quark at 10¹⁰ GeV moves the tangency top mass by +0.04 GeV; g3(M_Pl) 0.4977 vs 0.4872 | — | the quark does not fill the gap; in SMASH the scalar threshold must. Its trace is g3(M_Pl) (α₃⁻¹ lower by ≈ 2.2), visible only against a gauge condition at M_Pl (P13), not set yet |
| **S3.1 gravitons** | with λ(k_tr) = 0 the top mass is 170.78–170.95 GeV for any k_tr from 10¹⁵ to 10¹⁹ GeV; the measured mass needs k_tr = 3.8 × 10¹⁰ GeV, ξ ≈ M_Pl/k_tr ≈ 3 × 10⁸ (6 × 10⁷ with reduced M_Pl) | needs k_tr < 10¹⁵ GeV | **killed** as the cause. Published asymptotic safety predicts M_t,pole ≈ 171 GeV (Eichhorn and Held, 1707.01107): it sits on FOUNDATION, not on the measurement |
| S3.2 | M_h needed at the measured top: 128.67 (end point), 128.69 GeV (tangency), measured 125.20 | differs by more than the E1 budget | **killed** by the stated criterion; not independent of the top-mass gap (the same residual in M_h units) |
| S3.4 scalaron | r = 0.0033–0.0048 (N = 60–50) | — | witness only; the scalaron is already killed in S2.1 |
| **S4.1 potential** | one-loop λ_eff tangency: 170.83 GeV, shift +0.05 GeV | shift < 0.3 GeV | **killed** as the cause (a correction). The published two-loop gauge-independent bound is 171.2 ± 0.3 GeV (1408.0292); the 0.4 GeV between it and ours is not resolved here (different inputs and loop order) |
| **S5 state** | lifetime ≈ 10¹³⁹ years, > 10⁵⁸ years at 95 % (1707.08124) | — | not a cause of the gap; S5.2 and S5.3 open |

## What the negative results say

1. **The prediction does not depend on where gravity starts.** From 10¹⁵ to 10¹⁹ GeV the required top mass moves by 0.17 GeV. FOUNDATION's 170.8 GeV is therefore robust against the gravity decoder, and asymptotic safety (≈ 171 GeV) lands on the same value. Gravity is the mechanism that would *impose* FOUNDATION, not a correction that removes the gap.
2. **A sharp dichotomy if the top mass stays at 172.6 GeV:** either a positive scalar threshold below 4 × 10¹⁰ GeV, or a Higgs coupling to curvature ξ ~ 10⁸ (Higgs inflation uses ξ ~ 10⁴). Nothing in between closes the gap.
3. **The meter needs a second, independent witness.** Tangency removes the end-scale artefact but gains only × 1.6 in specificity against random deserts. S3.2 is not a second witness (same residual). The independent ones are m_t(m_t) from a threshold scan (S1) and the gauge running (P13); S2.2's mixing (0.037) is below today's Higgs-coupling reach.
4. **Of the full gap of 1.8 GeV**, up to ≈ 0.5 GeV can be read-out (S1), ≈ 0.05 GeV the potential (S4), nothing gravity at the Planck end (S3). The rest needs either a desert threshold below 4 × 10¹⁰ GeV or a top mass that moves down.

## Open

S2.3.3 gravitational waves from axion strings (needs a string-network calculation); S3.3 f_g and Δ₁₂₃; S4.2 scheme; S5.2 reheating against 3.8 × 10¹⁰ GeV; S5.3 multiple-point principle as a condition on the state. The step model of S2.1 ignores the feedback of new particles on the running; a full model of the singlet and of SMASH is the next run.
