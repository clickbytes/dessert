# P7 plan: what does the top mass say about the desert?

Written 2026-12-07, before any run of this study. The instrument is the Standard Model engine inherited from SEED (`engine`, `matching`, `critical`, pinned by `tests/test_engine.py`) and validated again by the gates below; P2 (validated) is not needed for the statistic, only for later use of D. Tolerances and the decision rule are fixed here.

## 1. Statistic

The meter of CHARTER.md section 3: if λ(M_Pl) = 0 holds, the desert supplies **D = −λ_SM(M_Pl)**. D_obs is −λ_SM(M_Pl) computed from measured inputs; its error σ_D comes from a Monte Carlo over the inputs (20,000 Gaussian draws, seed 7). Reported: central value (at the central inputs), σ_D (standard deviation of the draws), z = D_obs/σ_D, and D_obs in units of the budget B = 0.0019.

Running: `engine.run` on CPU in float64 from μ = M_t to `engine.MPL` (1.22 × 10¹⁹ GeV), 800 steps; convergence: 1600 steps must change every central value by less than 1 % of its σ_D, otherwise nothing is read.

Matching: `matching.start` (1307.3536 eqs. 55 to 60, three-loop QCD in y_t), with the theory errors of that paper, δλ = 0.00030 and δy_t = 0.00050, drawn as Gaussian shifts. Reported but not primary: the same with the four-loop QCD term `critical.dyt4` (1502.01030, read at L2 only).

## 2. Inputs (one row each)

| row | top mass | source |
|---|---|---|
| A | 172.60 ± 0.27 GeV, the Monte Carlo mass, taken as the pole mass | PDG 2026 listing, "OUR AVERAGE" (note `pdg-2026-top-alphas`, L2) |
| A′ | as A, with an extra 0.5 GeV added in quadrature for the Monte Carlo to pole interpretation | the 0.5 GeV is **a choice** (PDG: the uncertainty "is hard to quantify"); stated here before the run |
| B | the MS-bar mass from the cross section, 162.5 +2.1 −1.5 GeV, taken as m_t(m_t) and converted to the pole mass with `qcd.series` at four loops, a = α_s^(6)(m) | PDG 2026 listing (L2); 1502.01030 eq. 14 (L2); asymmetric error drawn as a split normal |
| R | 173.34 GeV with the other inputs of 1307.3536 (reference, no draws) | 1307.3536 |

Common inputs: α_s(M_Z) = 0.1180 ± 0.0009 (PDG 2026, eq. 9.25, note `pdg-2026-top-alphas`); M_h = 125.20 ± 0.11 GeV and M_W = 80.3692 ± 0.0133 GeV (SEED: `upstream/seed/docs/iterations/iter-134.md` and `upstream/seed/data/pdg-2024/values.md`, PDG 2024). Because two inputs rest on L2 notes, the result is **partial** in the sense of FRAMEWORK section 4 until those notes are raised to L3.

## 3. Forecasts (scenarios, not measurements)

σ_D recomputed with the top-mass error replaced by 0.1 GeV (a threshold scan), first with α_s as today, then with α_s to ± 0.0001; all other errors as today. Reported as the z a deficit equal to today's D_obs would have.

## 4. Gates (instrument), 1307.3536

Each passes when |value − target| ≤ tolerance.

| # | gate | target | tolerance | why |
|---|---|---|---|---|
| 1 | λ(M_Pl) at M_t 173.34, M_h 125.15, α_s 0.1184, M_W 80.384 | −0.0143 | 0.0001 | printed to three figures; same running and matching as the paper |
| 2 | dλ(M_Pl)/dM_t per GeV, symmetric difference over ± 1 GeV at the reference | −0.0066 | 0.0007 | eq. 61; the coefficient is a fit over a range printed to two figures, ours a local difference: 10 % |
| 3 | change of λ(M_Pl) for Δα_s = +0.0007, symmetric difference | +0.0018 | 0.0002 | eq. 61, as gate 2: 10 % |
| 4 | dλ(M_Pl)/dM_h per GeV, symmetric difference over ± 1 GeV | +0.0029 | 0.0003 | eq. 61, as gate 2: 10 % |

## 5. Decision rule (fixed now)

With z from row A (primary) and A′ (robustness):
- z(A) < 1 → no sign of anything in the desert from the meter; priority to the studies of an empty desert (P5, P6) before P4, P9, P10.
- 1 ≤ z(A) < 2 → the meter is inconclusive; P3 next, then P4, P9, P10 and P5, P6 in parallel.
- z(A) ≥ 2 and z(A′) ≥ 2 → a positive transfer is indicated; priority to P4, P9, P10.
- Row B differing from row A by more than 1 σ_D is reported as a tension between top-mass definitions, and the priority follows the smaller |z|.

## 6. What this does not decide

It assumes λ(M_Pl) = 0 and does not test it. It does not say what fills D. Rows A and B rest on L2 readings; the forecasts are scenarios.
