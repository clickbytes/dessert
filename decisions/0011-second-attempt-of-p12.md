# 0011: a second attempt at P12, with the singlet's couplings given at m_Z

Date: 2026-12-08. The owner was asked whether to leave P12 as it was or to make a second attempt. They answered: "wybieraj zawsze coś co posuwa nas do przodu w badaniach" (always choose what moves the research forward). This decision takes that answer as approval of the second attempt.

## Choice

P12 is attempted a second time. Attempt 1 (plan `5f15f5ecb8f2`, code `c6619e5`, gate 3 failed, gate 3 not converged) is kept unedited in `studies/P12-gambit-check/attempt-1/`.

The only physics change is one of the two causes that P12's plan named before attempt 1. 1705.07931 §4.4 sets "λ_S, which we set to zero at the renormalisation scale m_Z", and its spectrum is the full theory from m_Z. So in attempt 2 the singlet's couplings (λ_hS = 0.5, λ_S = 0) are given **at m_Z**, and the singlet runs from m_Z rather than from M_t. The Standard Model couplings at m_Z come from running `matching.start` at M_t down to m_Z with `sm.beta` at three loops. The other named cause, two-loop singlet running, is **not** taken up: no source for those β functions has been read at L3.

## Limits

- Targets and tolerances stay as frozen in attempt 1. The convergence rule also stays: a change at 4000 steps of at most 1 % of the tolerance.
- A failure in attempt 2 is reported as it is. A third attempt needs a new decision and a read source for the two-loop terms.
