# P5 plan: neutrinos and the empty desert

Written 2026-12-07, after P3 closed, before any run of this study.

## 1. Questions

(a) **The seesaw window of the meter.** Above which M_N does a seesaw with the measured mass scale move the meter by more than the budget? Taken from P3's grid G3 ([computed]), and recomputed here at the measured masses.
(b) **What the empty desert predicts for light neutrinos.** The νMSM (hep-ph/0503065, L3; 0708.3550, L3) requires "the mass of the lightest active neutrino is smaller than O(10⁻⁵) eV". With the PDG 2026 splittings and angles (note `pdg-2026-neutrino`, L3) that fixes, for each ordering, the sum Σm_ν and the range of m_ββ (free Majorana phases).

## 2. Computation

- Masses: lightest m_0 = 0 (and, as a check, 10⁻⁵ eV). Normal ordering (NO): m1 = m_0, m2 = √(m1² + Δm²21), m3 = √(m2² + Δm²32). Inverted (IO): m3 = m_0, m2 = √(m3² + |Δm²32|), m1 = √(m2² − Δm²21).
- m_ββ = |c12² c13² m1 + s12² c13² m2 e^{iα} + s13² m3 e^{iβ}|: its range over the phases (minimum and maximum, by a 360 × 360 scan).
- Errors: Monte Carlo over the PDG 2026 inputs (20,000 Gaussian draws, seed 11; asymmetric errors as split normals); reported: central value and 68 % interval.
- Seesaw scale: the M_N at which a single heavy neutrino (N = 1) and three degenerate ones (N = 3) give |D| = B = 0.0019, for m_ν = √(Δm²32 + Δm²21) (the heaviest light mass in NO with m1 = 0), with `extended.run` (P2), inputs of P7 row A, bisection in log₁₀ M_N on [10, 15].

## 3. Gates

| # | gate | source | target | tolerance | why |
|---|---|---|---|---|---|
| 1 | the seesaw lifetime bound for three N at 0.05 eV through this study's code | 1112.3022 | 14 | 0.48 | the instrument gate of P2, re-run |
| 2 | with m1 = 0 (NO), m3 computed equals √(Δm²32 + Δm²21) by direct arithmetic | SEED: definition | 0 (difference, eV) | 1e-12 | the mass code adds nothing |

## 4. What follows (fixed now)

- If the NO sum with m1 ≤ 10⁻⁵ eV is below the DESI DR2 ΛCDM limit (0.064 eV, 95 %, arXiv 2503.14738, read at L1: a pointer, not a gate) the νMSM prediction is alive; the IO sum is compared the same way.
- A candidate row **E15** is written (lightest neutrino below 10⁻⁵ eV: Σm_ν and the m_ββ range, for NO, with what decides it and what kills it), and **sealed** only if the review finds no input at L1 or L2 inside the prediction itself (the comparison with DESI and KamLAND-Zen is an outcome, not part of the prediction).
- (a) is reported as "the meter allows a seesaw up to M_N*"; it does not decide whether the seesaw exists.

## 5. What this does not decide

Whether the νMSM is right; leptogenesis; the keV line; heavy neutral lepton searches (pointers only).
