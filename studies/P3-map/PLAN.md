# P3 plan: how much of each resident fits in the budget?

Written 2026-12-07, after P2 was validated (attempt 2) and P7 closed, before any run of this study. Instrument: `extended.run` and `lifetime` as validated in P2, CPU float64.

## 1. Statistic

For a resident with parameters p, **D(p) = λ(M_Pl; SM + resident) − λ_SM(M_Pl)**, both run from the same inputs at μ = M_t to `engine.MPL` (1.22 × 10¹⁹ GeV). Inputs: the central point of P7 row A, M_t 172.60, M_h 125.20, α_s 0.1180, M_W 80.3692 (`matching.start`). A point is **non-perturbative** if any coupling of the state exceeds 4π, or is not finite, anywhere up to M_Pl (checked at M_Pl and by the run's minimum); such points are masked, not read.

D is also given as a shift of the critical top pole mass, ΔM_t = D / |s|, with s = dλ_SM(M_Pl)/dM_t computed by the run at the central point (symmetric difference ± 1 GeV).

## 2. Grids (log-uniform in mass)

| grid | resident | axes | fixed |
|---|---|---|---|
| G1 | real singlet, no vacuum value (Z2) | M_S 10² to 10¹⁸ GeV (49 points) × λ_hS 0 to 1.2 (49 points) | λ_s = 0.1 at M_S |
| G2 | real singlet with a vacuum value: G1's running plus the tree-level jump λ_hS²/(4 λ_s) at M_S (`conventions.threshold`) | M_S 10³ to 10¹⁸ GeV (46 points) × λ_hS 0 to 0.3 (46 points) | λ_s = 0.1 |
| G3 | N degenerate right-handed neutrinos, y_ν from m_ν at M_N | M_N 10⁸ to 10¹⁵ GeV (57 points) × m_ν 0.01 to 0.1 eV (19 points, log) | N = 1 and N = 3, two maps |
| G4 | a tree-level jump δλ at M_J, no running of its own | M_J 10³ to 10¹⁸ GeV (31 points) × δλ −0.02 to +0.02 (41 points) | — |

Steps: 2000; convergence: on every 7th point of each grid, 4000 steps change D by less than 1 % of B_0.0001 = 0.0008 × 0.01 = 8 × 10⁻⁶, else the grid is not read.

## 3. Contours (fixed now)

- D = ± B with B = 0.0019 (today's budget, CHARTER section 3) and B = 0.0008 (α_s to ± 0.0001);
- D = D_obs ± σ_D = +0.0105 ± 0.0030 (P7 row A, [computed]); the band D_obs ± σ_D is the "fills the meter" region.

Output: `data/P3-*.csv` (one row per grid point: parameters, D, ΔM_t, perturbative flag) and one figure per grid (`studies/P3-map/fig-*.png`).

## 4. Gates

| # | gate | source | target | tolerance | why |
|---|---|---|---|---|---|
| 1 | at λ_hS = 0, every G1 point has D = 0 | (SM limit, definition) | 0 | 10⁻¹² | no resident means no transfer; a check that the grid code adds nothing |
| 2 | KR-b point re-run through the grid code (inputs of 1407.6015 table 1, M_S 620, κ 0.185, λ_S 1 their convention) | 1407.6015 | −0.0029 | 0.0005 | the P2 gate, through the code of this study |
| 3 | the seesaw bound for three generations at m_ν 0.05 eV, through the grid code (bisection on the G3 machinery) | 1112.3022 | 14 | 0.48 | the P2 gate, through this study's code |

Gate 1 rests on a definition, not on a paper; its source is written "SEED: definition" in `study.toml` (no literature note applies).

## 5. What the map will mean (fixed now)

- For each grid: the region with |D| ≤ B is "invisible to the meter"; the band D_obs ± σ_D is "fills the meter".
- For G1 and G2 the report gives, at each mass, the λ_hS range of the band; for G3 the M_N above which |D| > B (a loss of transfer); for G4 the δλ of the band at each M_J.
- No point is claimed allowed or excluded by other experiments: that is P4, P5, P9 and P10.

## 6. What this does not decide

One-loop running of the residents only; λ_s fixed at 0.1 in G1 and G2 (other values are not mapped); no two residents at once.
