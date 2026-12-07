# P2 report: the first run of the nine gates

Run on 2026-12-07 with `run.py` at code commit `0e33f52` under the plan frozen at `ade8b9bb7cba` (committed before the run). CPU, float64, 2000 RK4 steps, checked against 4000. Output: [`output.txt`](output.txt), [`results.json`](results.json) (`read: false`).

## 1. Result

**Four gates failed and two values did not converge. By the plan (section 5) nothing may be read from the instrument, and the study stays at `planned`.**

| # | gate | value | target ± tolerance | result |
|---|---|---|---|---|
| 1 | KR-0: Standard Model λ(1.2×10¹⁹), table 1 inputs | −0.012423 | −0.0123196 ± 0.0001 | **fail** (off by 1.03×10⁻⁴) |
| 2 | KR-a: λ(M_Pl), 795 GeV | −4.4×10⁻⁵ | 0 ± 0.0005 | pass; **not converged** (4000 steps: −3.8×10⁻⁵) |
| 3 | KR-b: λ(M_Pl), 620 GeV | −0.002963 | −0.0029 ± 0.0005 | pass |
| 4 | KR-c: κ(M_Pl) | 0.42345 | 0.424 ± 0.005 | pass; **not converged** (4000 steps: 0.42340) |
| 5 | KR-d: λ_S(M_Pl) | 4.654 | 4.66 ± 0.1 | pass |
| 6 | GAMBIT-0: calibrated M_t | 176.76 GeV | 173.34 ± 6.84 | pass (but see 2.3) |
| 7 | GAMBIT-λ: smallest λ | +0.00635 | 0.0522133 ± 0.005 | **fail** |
| 8 | GAMBIT-μ: log₁₀ scale | 10.36 | 9.146 ± 0.3 | **fail** |
| 9 | seesaw: log₁₀ M_N*, three N | NaN | 14 ± 0.48 | **fail** (no result) |

Reported, not gates: M_N* for one generation 10^14.45 GeV; the Standard Model minimum at the calibrated M_t is at 7.3×10¹⁶ GeV (GAMBIT: 2.514×10¹⁷).

## 2. What went wrong (analysis after the run; none of it is a gate and none of it changes a result above)

1. **Gate 1.** The Standard Model alone from the paper's own table-1 inputs lands 1.03×10⁻⁴ from the printed λ(M_Pl). It is not the choice of M_Pl (1.22×10¹⁹ gives −0.012420) and not the loop order (two loops gives −0.01314). It is a real difference between our three-loop running and theirs, 0.8 % of the value. My tolerance of 10⁻⁴ was set before the run and was too tight by a hair; the printed λ is given to six figures, so the difference is not rounding. This stays recorded as a failure.
2. **Convergence (gates 2 and 4).** A sharp switch-on of the singlet inside an RK4 step gives an error of first order in the step. The same point at 500, 2000 and 8000 steps gives −5.6, −4.4 and −4.1×10⁻⁵. This is a defect of the instrument: thresholds must fall on step boundaries. The values passed their gates, but the plan's own convergence rule marks them as not to be read.
3. **GAMBIT (gates 6 to 8).** The calibration gave M_t = 176.76 GeV, 1.5σ above GAMBIT's prior centre and at a scale of the Standard Model minimum (7×10¹⁶ GeV) 3.5 times lower than printed. More telling is the size of the singlet's effect: GAMBIT's gap between the singlet minimum and the Standard Model minimum is 0.0522 − (−0.0376) = 0.090; ours is 0.042 at M_t = 173.34 and 0.044 at 176.76. The ratio is 2.05 at both top masses, so it is not a question of the top mass. **Hypothesis:** GAMBIT's quartic is twice ours (FlexibleSUSY's Standard Model is, from memory, written with ½ λ |H|⁴), so that its numbers are 2 λ_house. Halved, the printed values become SM −0.0188 and singlet +0.0261, to be compared with our +0.028 at M_t = 173.34 (singlet from M_t) and an M_t of about 174. This is **a pointer to read, not a result**: the convention is not in the text of 1705.07931 that was read, only the singlet terms (eq. 1). The plan's gates 6 to 8 therefore compared numbers in two different conventions.
4. **Seesaw (gate 9).** The bisection bracket [10¹¹, 10¹⁶] GeV includes M_N = 10¹⁶, where y_ν = 4 and the running overflows; the bracket test then failed and returned NaN. A scan inside the bracket shows ln P0 changing sign between 10¹⁴ and 10¹⁴·⁵ GeV for three generations (−328 at 10¹⁴, +416 at 10¹⁴·⁵) and the one-generation value is 10^14.45, both close to the printed 10¹⁴. This is a defect of the bracket, not yet a physics result, and it is not read as one. It also shows the answer is steep: ln P0 moves by hundreds per half decade, so the tolerance of a factor 3 is generous and the result depends on the three-generation rule (3/2 + N, the trace factor N) that the plan marked as arithmetic.

## 3. What is established

- The two Khan and Rakshit points (gates 3 and 5) agree to about 2 % and 1 %, and the normalisation of the singlet's self-coupling (their λ_S = 6 λ_s) is therefore confirmed to the same level by a printed number, not only by consistency. This is not usable yet, because the study is not validated.
- The failure to reproduce GAMBIT is most likely a mismatch of conventions, not of the extension; this must be checked in the source of FlexibleSUSY/SARAH (L3) before anything is said.

## 4. What it takes to go on (an owner decision)

The framework forbids re-freezing a plan after its run (`dessert.py freeze` refuses while `results.json` exists), and I will not remove it without a decision. A second attempt needs:

1. a decision file (0005) that names this report and says why a second attempt is allowed;
2. a dated amendment of PLAN.md that fixes, **before** any new run: the GAMBIT convention (after reading it); thresholds on step boundaries; a bracket for the seesaw bisection that stops below the Landau pole (and, if y_ν > 1 occurs in the bracket, fails explicitly); a tolerance for gate 1 stated with the reason for the new number;
3. a new freeze and commit, then a new run, with this run kept in the history as attempt 1.

The changes are decided after seeing the data. REVIEW question 2 therefore applies in full, and the amendment must say that.

## 5. Not yet answered

`REVIEW.md` is not written: the study cannot close, and the six questions are better answered after attempt 2.
