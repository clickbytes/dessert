# P12 report: the GAMBIT gates with the convention fixed (state: planned, as P2 attempt 1)

Plan frozen at `5f15f5ecb8f2`; `run.py` committed before the run. **The run may not be read as a validation.** Gate 3 failed, and the scale of the minimum missed the convergence criterion by a hair (0.004 against an allowed 0.003 decades). Numbers [computed].

## 1. Gates

| # | gate | value | target | result |
|---|---|---|---|---|
| 1 | GAMBIT-0, calibration (known to pass, plan §2) | M_t = 173.97 GeV | 173.34 ± 6.84 | pass; 0.8σ from GAMBIT's likelihood 173.34 ± 0.76 |
| 2 | GAMBIT-λ: smallest λ at λ_hS 0.5 | **+0.0240** | 0.0261 ± 0.005 | **pass** (attempt 1 of P2, without the convention: +0.0064 against 0.0522, a factor 8 off) |
| 3 | GAMBIT-μ: log₁₀ scale of that minimum | **9.78** | 9.15 ± 0.3 | **fail** by 0.33 beyond the tolerance (a factor 4.3 in scale, against an allowed 2) |

Reported, not gates:
- At the calibrated M_t, the Standard Model minimum sits at 2.16 × 10¹⁷ GeV (GAMBIT printed 2.514 × 10¹⁷).
- GAMBIT's best-fit point: −0.018815 against the printed −0.0375935/2 = −0.018797. That is a difference of 1.8 × 10⁻⁵, at scales 2.16 × 10¹⁷ against 2.523 × 10¹⁷.

## 2. Reading

- **The size of the singlet's effect is reproduced.** GAMBIT's halved gap between singlet and SM minimum is 0.0261 + 0.0188 = 0.0449; ours is 0.0240 + 0.0188 = 0.0428 (5 % less). This was the failure of P2's attempt 1, and it was a factor 2 of convention. Decision 0010 holds.
- **The position of the singlet's minimum is not reproduced within a factor 2.** With λ_hS = 0.5, λ is positive and nearly flat from about 10⁸ to 10¹² GeV, so the scale of its smallest value moves by decades for a change of 10⁻⁴ in its shape. The plan named two likely causes before the run: one-loop against two-loop singlet running, and λ_hS taken at M_t instead of m_Z. Neither was tested; no rerun.
- **Convergence of gate 3.** The scale changes by 0.004 decades between 2000 and 4000 steps, because the minimum of a flat curve is found on the step grid. The value of λ there converges (gate 2 passes the same check). By the plan's rule the run is still marked as not to be read.

## 3. What this changes

Nothing in the instrument and nothing in any closed study. P2's validation stays as it was (six gates against 1407.6015 and 1307.3536). GAMBIT now confirms the size of the singlet's effect, but not the scale of its minimum. No study used that scale.
