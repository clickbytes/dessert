# 0005: a second attempt at the gates of P2

Date: 2026-12-07. Proposed by the assistant on a branch; **approved by the owner on 2026-12-07**, together with leave to push each clean step to `main`. It answers section 4 of [the P2 report](../studies/P2-instrument/attempt-1/REPORT.md), which asks for exactly this file before anything else is done.

## Choice

P2 may be attempted a second time. Attempt 1 (plan frozen at `ade8b9bb7cba`, code at `0e33f52`, four gates failed, two values not converged) stays in the history as it is: its `REPORT.md`, `output.txt` and `results.json` are kept, unedited, in `studies/P2-instrument/attempt-1/`.

## Why a second attempt is allowed

- Three of the four failures point to the instrument or to the comparison, not to the physics being tested: a threshold switched on inside an integration step (first-order error), a bisection bracket that reaches the Landau pole, and gates 6 to 8 that most likely compared numbers in two conventions of the quartic.
- The fourth (gate 1, 1.03 × 10⁻⁴ against a tolerance of 10⁻⁴) is a real difference of 0.8 % between two three-loop runnings. It is not to be removed by widening the tolerance alone: the amendment must give a reason for whatever tolerance it states, fixed before the run.
- Without a validated instrument P3, P6, P7 and P9 cannot start, so the project stops here otherwise.

## What the amendment of PLAN.md must fix, before any new run

1. **The convention of 1705.07931** (GAMBIT), read at L3 from the source of the spectrum generator and shown in `src/dessert/conventions.py`. If the factor of two is not found there, gates 6 to 8 stay as they are and are expected to fail again.
2. **Thresholds on step boundaries**, with the convergence rule unchanged.
3. **The bracket of the seesaw bisection** ends below the Landau pole, and a point with y_ν above 1 fails explicitly.
4. **Gate 1**: either the tolerance stays at 10⁻⁴ and the cause of the 0.8 % is found, or a new tolerance is stated with its reason.
5. **A statement that these changes were chosen after seeing the data of attempt 1**, as review question 2 requires, with an estimate of how far each could move a gate.

## An outside observation that bears on point 2

A second implementation exists outside this repository: the scripts `seed_lambda.py`, `s_relic.py` and `pq_window.py` written in a cloud session on 2026-12-07 (the handover package; same `beta` function as `src/dessert/sm.py`, its own one-loop extension, thresholds as step functions). Re-run on the owner's machine on 2026-12-07, it shows the same defect: for a scalar at 1 TeV with a heavy neutrino, the portal coupling that makes λ(M_Pl) and β_λ(M_Pl) vanish is 0.30464 at 800 steps, 0.30497 at 3,200 and 0.30492 at 6,400 and 12,800, while the Standard Model alone does not move (critical pole mass 170.9716 GeV at every step count from 400 to 12,800). These numbers are from an instrument that has passed no gate; they are a pointer to the defect, not a result, and nothing is read from them.

## What this decision does not do

It freezes nothing and runs nothing. It does not change a gate, a tolerance or a target. The amendment is written, frozen and committed after this file is approved, and before the run.

## Fallback

If the convention of 1705.07931 cannot be established at L3, gates 6 to 8 are moved out of P2 by a further decision that names them; they are not replaced by weaker tests under the same names.

## Owner's acceptance, 2026-12-08

The owner was asked whether they accept that the tolerance of gate KR-0 was doubled (0.0001 → 0.0002) after seeing attempt 1. The doubling is stated in PLAN amendment 1, REPORT and REVIEW of P2. The owner answered **"Akceptuję KR-0"** (I accept KR-0). P2's validation stands without that reservation.
