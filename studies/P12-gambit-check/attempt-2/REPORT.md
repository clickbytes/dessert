# P12 report, attempt 2: the GAMBIT gates with the singlet given at m_Z (state: planned)

Plan with amendment 1 frozen at `3eddb1e5f95a` (decision 0011); code committed before the run. Attempt 1 is in [`attempt-1/`](../attempt-1/REPORT.md). **The run may not be read as a validation.** Gate 3 failed again, and its scale again missed the convergence rule by a hair (0.004 decades against 0.003). The round trip M_t → m_Z → M_t returns the couplings within 1.3 × 10⁻¹⁵. Numbers [computed].

## 1. Gates, both attempts

| # | gate | attempt 1 (singlet from M_t) | attempt 2 (from m_Z) | target |
|---|---|---|---|---|
| 1 | calibration M_t (known) | 173.97 GeV | 173.97 GeV | 173.34 ± 6.84 |
| 2 | smallest λ at λ_hS 0.5 | 0.0240, pass | **0.0270, pass** | 0.0261 ± 0.005 |
| 3 | log₁₀ scale of that minimum | 9.78, fail | **9.51, fail** (0.07 beyond the tolerance) | 9.146 ± 0.3 |

Reported, not gates: GAMBIT's best-fit point gives −0.018815 against −0.018797 (printed −0.0375935, halved), at 2.14 × 10¹⁷ GeV against 2.523 × 10¹⁷.

## 2. Reading

- **Giving the couplings at m_Z, as GAMBIT does, moved both numbers toward GAMBIT.** The singlet's effect now agrees to 3 %. The scale of its minimum moved from a factor of 4.3 to a factor of 2.3 off, against an allowed 2. The plan's diagnosis was right in direction.
- The remaining 0.07 decades are within what the other named cause, the two-loop singlet running, can plausibly move on such a flat curve. That is not tested: no source for those terms is read at L3.
- **Convergence of gate 3 fails for the same reason as before.** The minimum of a nearly flat λ(μ) is located on the step grid; its value converges, its position does not to 1 %. The plan's rule marks the run as not to be read, and it is not.

## 3. What this changes

The instrument and the closed studies are unchanged. As a check against GAMBIT, P12 now shows that the size of the singlet's effect agrees within 3 % after the factor 2 of convention, with one more GAMBIT number (the best-fit minimum) agreeing within 10⁻⁴. The scale of a flat minimum agrees within a factor 2.3, not 2. A third attempt needs a read source for the two-loop singlet β functions (decision 0011).
