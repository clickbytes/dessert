# P14 plan: which decoder hides the 1.6 GeV?

Written 2026-12-08, before any run of this study. Owner's question: the critical top mass (λ = 0 at the Planck end) sits about 1.6 GeV below the measured Monte Carlo mass (1.7 to 2.1 σ with the full budget, SEED row E1). Five suspects, one per branch. Each branch has a kill criterion fixed here. A suspect is called **responsible** only if it closes the gap **and** passes a second, independent meter.

Instrument: the three-loop Standard Model running of SEED iteration 134 (`rge134.py`, beta functions of 1307.3536), inputs through `start(M_t, M_h, α_s)` of `crit134.py`: M_t = 172.57 GeV, M_h = 125.20 GeV, α_s = 0.1180. Gate G0: λ(1.22 × 10¹⁹ GeV) = −0.0106 ± 0.0001 at these inputs (iteration 134).

The statistic common to all branches is the **tangency** form of FOUNDATION, min over μ ≤ M_Pl of λ(μ) = 0 (invariant under the choice of end scale), reported beside the old end-point form λ(M_Pl) = 0.

## S1 Read-out (Monte Carlo → pole → MS-bar)

- S1.1 Table of top-mass determinations: value, scheme, error, from PDG and the primary papers. Kill: if the spread between definitions, together with the stated Monte Carlo-to-pole interpretation uncertainty, is below 0.5 GeV, S1 cannot close the gap alone.
- S1.2 Invariant read-out m_t(m_t): E14 (161.44 ± 0.29) against each cross-section value. Forecast: the σ by which a threshold scan (0.1 GeV) would separate E14 from today's central m_t(m_t).
- S1.3 Pole-mass renormalon ambiguity from the literature; upper bound on its share of the gap.

## S2 Desert D (new particles)

- S2.1 Tangency criterion applied to threshold models: a step of height h at scale m. Report the required h(m) and the largest m that can satisfy tangency. Kill: any model whose positive contribution starts above the SM instability scale (λ_SM = 0), or whose contribution is negative.
- S2.1.2 Noise: 2000 random desert histories (30 random thresholds each, log-uniform scales between 10³ and 10¹⁹ GeV, steps of random sign and size drawn uniform in ±0.004, seed 14). Report the fraction passing the end-point criterion |λ(M_Pl)| ≤ B and the fraction passing tangency |min λ| ≤ B with λ ≥ −B everywhere (B = 0.0019). The ratio is the gain in specificity.
- S2.2 Singlet at 1 TeV: the mixing angle that gives the required h, from δλ ≈ sin²θ (m_S² − m_h²)/(2v²). Kill: if that angle is excluded by published Higgs-coupling limits.
- S2.3.1 SMASH: add the KSVZ quark (Dirac, colour triplet, Y = −1/3) above m_Q = 10¹⁰ GeV at one loop to the gauge running; report the shift of the tangency top mass and of g3(M_Pl).
- S2.3.3 Gravitational waves from axion strings: not computed in this study (needs a string-network calculation); recorded as open.

## S3 Gravitons in loops

- S3.1 With gravity making λ irrelevant above a transition scale k_tr, λ(k_tr) ≈ 0. Report the top mass needed for λ(k_tr) = 0 as a function of k_tr, and the k_tr at which the measured top mass satisfies it. Kill: if closing the gap needs k_tr below 10¹⁵ GeV (no gravitational mechanism without a large non-minimal coupling); report the coupling ξ ≈ M_Pl/k_tr that would be needed.
- S3.1.1.1 Compare with the published top-mass predictions of asymptotic safety (Eichhorn and Held), read at the source.
- S3.2 Higgs mass at the measured top mass from λ(k_tr) = 0 (Shaposhnikov and Wetterich 2009 logic). Kill: if it differs from 125.20 by more than the budget of E1.
- S3.4 Scalaron: r = 12/N² for N = 50 to 60 (no computation beyond the formula).

## S4 Read-out of the potential

- S4.1 One-loop effective quartic λ_eff(φ) = λ(φ) + (1/16π²)[(3/8)g₂⁴(ln(g₂²/4) − 5/6) + (3/16)(g₂²+g_Y²)²(ln((g₂²+g_Y²)/4) − 5/6) − 3y_t⁴(ln(y_t²/2) − 3/2)] at μ = φ (Landau gauge; the zero of λ_eff is gauge independent at this order). Tangency of λ_eff gives a top mass. Kill: if it differs from the tangency of λ by less than 0.3 GeV, S4 is a correction, not a cause. Compare with the published 171.2 ± 0.3 GeV (1408.0292), which uses two loops.

## S5 Vacuum state

- S5.1 Lifetime of the electroweak vacuum from the literature. S5.2, S5.3: recorded as open questions, no statistic.

## Outputs

`run.py` (this study), `output.txt`, `results.json`, `REPORT.md`. Every number in REPORT.md comes from output.txt or from a source read for it.
