# P3 report: the map of the budget

Plan frozen at `a0a216f2e69c`; `run.py` committed before the run; CPU float64, 2000 steps, convergence against 4000 on every 7th point: all five grids converged. Gates: all three pass (D = 1.1 × 10⁻¹⁵ at zero coupling; KR-b −0.00296 against −0.0029 ± 0.0005; seesaw 10^14.171 against 10^14 ± 0.48). Inputs: P7 row A (M_t 172.60), λ_SM(M_Pl) = −0.01047, slope −0.00648 per GeV. All numbers are [computed]. Data: `data/P3-*.csv`; figures: `fig-*.png`.

## 1. What each resident does to the meter

| resident | sign of D | fills D_obs = +0.0105 ± 0.0030 where |
|---|---|---|
| G1 singlet, no vacuum value, λ_s = 0.1 | positive | λ_hS ≈ 0.18–0.20 at 100 GeV, 0.20–0.23 at 1 TeV, 0.25–0.30 at 10⁶ GeV, 0.35–0.43 at 10¹¹ GeV, rising steeply above 10¹⁶ GeV (fig-G1) |
| G2 singlet with a vacuum value (jump λ_hS²/4λ_s plus running), λ_s = 0.1 | positive | λ_hS ≈ 0.053–0.073 at every mass from 1 TeV to 10¹⁸ GeV: the tree-level jump does the work, so a much weaker portal suffices (fig-G2) |
| G3 right-handed neutrinos | **negative only** (D from −5 × 10⁻¹⁰ to −4.4 for N = 1, to −8.6 for N = 3) | nowhere: they move the meter the wrong way. |D| exceeds B = 0.0019 above M_N ≈ 7.5 × 10¹³ GeV for N = 1 and ≈ 4.2 × 10¹³ GeV for N = 3 at m_ν ≈ 0.05 eV (between 1.8 × 10¹³ and 4 × 10¹⁴ GeV over m_ν 0.01–0.1 eV) |
| G4 jump δλ at M_J | sign of δλ | δλ ≈ +0.006 to +0.010 at 1 TeV, +0.009 to +0.014 from 10⁸ to 10¹⁵ GeV (fig-G4): a jump about equal to D_obs, nearly independent of where it sits |

Non-perturbative points (a coupling above 4π before M_Pl): 459 of 2401 in G1 (large λ_hS), 69 in G2, 1 and 9 in G3, none in G4; masked.

## 2. Reading

- **Bosons fill the meter, fermions empty it**, as CHARTER section 3 said by arithmetic; now computed. A seesaw at the scale suggested by m_ν ≈ 0.05 eV with M_N above ≈ 5 × 10¹³ GeV makes the meter's tension worse, not better.
- **The singlet that fills the meter has λ_hS ≈ 0.2** if it is near the TeV and has no vacuum value; it is then a candidate for dark matter, which P4 tests against direct detection.
- **A singlet with a vacuum value fills it with λ_hS ≈ 0.06 at any mass up to M_Pl** (for λ_s = 0.1): such a resident can hide far above any collider. This is the content of the "threshold" mechanism (1203.0237, 1203.0156) put on the meter's scale; P9 and P10 use it.
- The budget contours (|D| = B) lie at λ_hS ≈ 0.1 at 100 GeV in G1: a singlet with a portal below that is invisible to the meter.

## 3. What this does not show

One resident at a time, λ_s fixed at 0.1, one-loop terms for the residents, the central inputs only (no error band on the contours). It says nothing about whether a point is allowed by other experiments.
