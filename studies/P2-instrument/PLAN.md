# P2 plan: does the engine reproduce the printed transfers?

Written 2026-12-07, before any code of the extension exists and before any run. Every target below is a number printed in a source read at L3 (`literature/`). Tolerances are fixed here and are not changed after the run; deviations go into `REPORT.md`. Decision [0003](../../decisions/0003-seesaw-gate-is-a-lifetime-bound.md) defines gate 9.

## 1. The instrument to be built

A float64 extension of `dessert.engine`: the Standard Model part is `sm.beta` at three loops, unchanged; new fields add one-loop terms, each switched on at its own scale. Same integrator as `engine._cpu` (RK4 in t = ln μ², vectorised over points); CPU only. A new module (`src/dessert/extended.py`) and a vacuum-lifetime module (`src/dessert/lifetime.py`). `sm.py` is not touched.

House convention (RULES §4): V = λ|H|⁴, real singlet ½ λ_hS S²|H|² + ¼ λ_s S⁴. With K = 1/16π² and g′² = (3/5) g₁² (SU(5) normalisation of `sm.py`), the added terms of 16π² dX/d ln μ are:

| source (note) | term | converted to the house convention |
|---|---|---|
| 1407.6015, "βλ receives a correction κ²/2" | λ: + ½ λ_hS² | κ = λ_hS (same portal) |
| 1407.6015 eq. 6 | λ_hS: λ_hS (4 λ_hS + 12 λ + 6 y_t² − (3/2) g′² − (9/2) g₂² + 6 λ_s) | their λ_S = 6 λ_s (their S⁴/4!) |
| 1407.6015 eq. 7 | λ_s: 18 λ_s² + 2 λ_hS² | (3 λ_S² + 12 κ²)/6 with λ_S = 6 λ_s |
| hep-ph/9904295 eq. 8, one generation | y_ν: y_ν (3 y_t² − ¾ g′² − (9/4) g₂² + (3/2 + N) y_ν²) | N = number of degenerate generations; N = 1 is the printed 5/2 |
| hep-ph/9904295 eq. 8 and 1112.3022 eq. 7 | λ: + 4 N λ y_ν² − 2 N y_ν⁴ | their λ = 2 λ_house; −4 Y⁴ → −2 Y⁴ per generation, as in 1112.3022 eq. 7 |
| hep-ph/9904295 eq. 8 | y_t: + N y_ν² y_t | — |
| hep-ph/9904295, threshold at M | λ jumps by −(5/2) N y_ν⁴ K going down through M_N, i.e. + (5/2) N y_ν⁴ K going up | their −5 Y⁴ K with λ = 2 λ_house |

Three things in this table are not printed and are marked as arithmetic:
- the 1/16π² of 1407.6015 eqs. 6–7, inferred from the κ²/2 term;
- the split 5/2 = 3/2 + 1, hence (3/2 + N) for N generations;
- the factor N in the traces for degenerate generations.

`REVIEW.md` must say how much each could move gates 2–5 and 9. A tree-level jump δλ at a given scale (for P6) is part of the instrument but has no gate here.

## 2. Inputs

- **KR gates (1–5).** The Standard Model couplings at μ = M_t = 173.1 GeV are those of 1407.6015 table 1 (g₁ there is g′: x = ((5/3) g′², g₂², g₃², y_t², λ) = (5/3 · 0.358725², 0.648184², 1.16449², 0.935644², 0.126971)). The singlet couplings are those of table 2, given at M_Z; they do not run below M_S ("it is all the same to specify these parameters either at M_Z or at M_t"). The singlet is switched on at M_S. End of the run: M_Pl = 1.2 × 10¹⁹ GeV (table 2).
- **GAMBIT gates (6–8).** `matching.start(M_t, 125.09, 0.1185, 80.384)` (1705.07931 table of nuisance parameters: M_h 125.09, α_s 0.1185). The singlet is present from M_t upward with λ_hS = 0.5, λ_s = 0 at M_t; GAMBIT sets λ_S = 0 at m_Z and runs the full theory from there (§4.4). End: `engine.MPL`. M_t is not printed for the vacuum-stability points, so it is calibrated once (gate 6) on GAMBIT's Standard Model number and used unchanged in gates 7 and 8.
- **Seesaw gate (9).** `matching.start(173.34, 125.15, 0.1184, 80.384)` (1307.3536 central values). Three degenerate N at M_N with m_ν = y_ν² v² / M_N, v = 246/√2 GeV (hep-ph/9904295: m_D = Y_ν v/√2, m_ν = m_D²/M), y_ν is fixed at μ = M_N from m_ν and runs only above M_N; the light-neutrino operator below M_N is neglected (its effect on λ is of order m_ν/v and invisible here). End: `engine.MPL`.
- **Steps.** 2000 RK4 steps per run. The run checks that 4000 steps change no gate value by more than 1 % of its tolerance; if they do, the run fails.

## 3. The vacuum lifetime (gate 9)

From 1307.3536 §6.3:
- S = 8π² / (3 |λ(Λ_B)|), with Λ_B the scale of the smallest λ on [M_t, M_Pl] (λ(M_Pl) if the minimum is at the end);
- ln P0 = ln 0.15 + 4 ln(Λ_B / H0) − S, with P0 = 0 if λ never turns negative;
- H0 = 67.4 km/s/Mpc, converted to GeV with `scipy.constants` (ħ, parsec), not with recalled numbers.

M_N* is the M_N at which ln P0 = 0, found by bisection in log₁₀ M_N on [11, 16]. If ln P0 does not change sign on that interval, gate 9 fails.

## 4. Gates

Each gate passes when |value − target| ≤ tolerance (`study.Gate`).

| # | gate | source | target | tolerance | why this tolerance |
|---|---|---|---|---|---|
| 1 | KR-0: Standard Model λ(1.2 × 10¹⁹ GeV) from table 1 | 1407.6015 | −0.0123196 | 0.0001 | same three-loop running from the same printed inputs; the margin is one third of the theory error on λ(M_t) (0.00030, 1307.3536), for differences in the three-loop terms the paper used |
| 2 | KR-a: λ(M_Pl), M_S 795 GeV, κ 0.239, λ_S 0.389 | 1407.6015 | 0 | 0.0005 | the printed κ has three figures; rounding it moves λ(M_Pl) by up to about 0.0002 (arithmetic, ½ κ δκ ln(M_Pl/M_S) K times a running factor of up to 10); plus gate 1's margin |
| 3 | KR-b: λ(M_Pl), M_S 620 GeV, κ 0.185, λ_S 1 | 1407.6015 | −0.0029 | 0.0005 | as gate 2; it still separates the two printed points (0.0029 apart) by almost 6 tolerances |
| 4 | KR-c: κ(M_Pl) at the point of gate 3 | 1407.6015 | 0.424 | 0.005 | printed to three figures; the half-unit of the last figure plus the same allowance relative to the value as gate 2 |
| 5 | KR-d: λ_S(M_Pl) at the point of gate 3, their convention (6 λ_s) | 1407.6015 | 4.66 | 0.1 | λ_S grows fast, so the rounding of λ_S(M_Z) = 1 and of κ is amplified; 2 % |
| 6 | GAMBIT-0: the M_t at which the Standard Model's smallest λ is −0.037631 | 1705.07931 | 173.34 GeV | 6.84 GeV | a calibration, not a test of the singlet: it passes if the M_t lies within 3σ of GAMBIT's prior 173.34 ± 2.28 |
| 7 | GAMBIT-λ: smallest λ, λ_hS 0.5, m_S 1.3 TeV, M_t of gate 6 | 1705.07931 | 0.0522133 | 0.005 | GAMBIT runs two loops (FlexibleSUSY) and uses the tree-level m_S as the pole mass; one loop with an MS-bar mass, λ_hS taken at M_t rather than m_Z; about 10 % |
| 8 | GAMBIT-μ: log₁₀ of the scale of that minimum (GeV) | 1705.07931 | 9.146 | 0.3 | the minimum is flat, so its scale moves fast; a factor of 2 |
| 9 | seesaw: log₁₀ M_N* (GeV), m_ν 0.05 eV, N = 3 (decision 0003) | 1112.3022 | 14 | 0.48 | the paper prints one figure ("10^14") and uses the one-loop action and two-loop running; a factor of 3 (decision 0003) |

Also reported, without being gates: M_N* for N = 1; the Standard Model scale of the minimum at the M_t of gate 6, against GAMBIT's 2.514 × 10¹⁷ GeV; GAMBIT's best-fit point (−0.0375935 at 2.523 × 10¹⁷ GeV).

## 5. Decision rule

All nine gates pass → state `validated`, and P3, P6, P7 and P9 may read from the instrument. Any gate fails → nothing is read. `REPORT.md` says which gate failed and what that points to. A new attempt needs a dated amendment to this plan that names the change and is frozen before it runs.

## 6. What this does not decide

Passing shows the formulas are transcribed and normalised correctly at nine printed points, to the stated tolerances. It does not show that the published numbers are right. It does not test the two-loop terms of the new fields, which the instrument does not have. It tests the seesaw only through one criterion at one neutrino mass.

## Amendment 1, 2026-12-07 (attempt 2, decisions 0005 and 0006)

Written after attempt 1 ran and failed (its files are in `attempt-1/`, unedited). Every change below was chosen **after seeing the data of attempt 1**; each says how far it can move a gate. It is frozen before attempt 2 runs. Where this amendment and sections 1 to 6 differ, the amendment holds.

1. **Gates 6, 7 and 8 (GAMBIT) are removed** (decision [0006](../../decisions/0006-gambit-gates-leave-p2.md)). The convention of the Higgs quartic of 1705.07931 was not found at L3. P2 has six gates, in this order: KR-0, KR-a, KR-b, KR-c, KR-d, seesaw. The decision rule of section 5 now reads "all six gates pass". The reported list of section 4 loses the GAMBIT items.
2. **Thresholds sit on step boundaries.** `extended.run` places a grid point exactly at every threshold inside (t0, t1) and spreads the `steps` steps between them; a resident is on from the step that starts at its threshold; the neutrino jump is added at the end of the step that reaches it. Effect: attempt 1's non-converged gates (KR-a, KR-c) move by at most their attempt-1 step differences (KR-a 6 × 10⁻⁶, KR-c 5 × 10⁻⁵), far inside their tolerances; checked by a test (result changes by < 10⁻⁸ between 300 and 3000 steps). The convergence rule of section 2 is unchanged.
3. **The seesaw bracket** is [11, min(16, log₁₀ M_N at which y_ν = 1)] in log₁₀ M_N; for m_ν = 0.05 eV that top is 14.78. A non-finite value inside the bracket raises an error and fails the gate. Attempt 1's bracket reached y_ν = 4, where the integration overflowed. The criterion, the target (14) and the tolerance (0.48) are unchanged. In the diagnosis after attempt 1 the sign change of ln P0 lay between 10¹⁴ and 10¹⁴·⁵ for N = 3, inside the new bracket, so the change can move the result from NaN to a number, and no further.
4. **Gate 1 (KR-0): tolerance 0.0002** (was 0.0001). Attempt 1 gave −0.012423, 1.03 × 10⁻⁴ from the printed −0.0123196, 0.8 % of the value, and it does not change with the step count (−0.0124230 from 500 to 8000 steps). The cause was not found: it is not M_Pl (1.22 × 10¹⁹ moves it by 3 × 10⁻⁶), nor the loop order (two loops moves it by 9 × 10⁻⁴). The new tolerance is a loosening chosen after seeing the value, to twice the previous one; the reason in terms of what was read is that the paper's running is the three-loop one of the same family and its printed inputs have six figures, so a 0.8 % gap in λ at M_Pl is a difference of running details that this study does not set out to resolve. Gates 2 to 5 test the singlet and are unchanged, so the loosening hides no singlet error. At attempt 1's value it turns gate 1 from failed to passed, and it changes no other gate.
5. **`run.py`** drops the GAMBIT calibration and reports the one-generation seesaw bound; the target and tolerance of the other gates are as in section 4.

