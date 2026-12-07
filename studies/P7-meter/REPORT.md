# P7 report: the meter

Plan `PLAN.md` frozen at `411f95f714f8` (commit `f988261`), run with `run.py` (code commit before the run), CPU float64. All four gates pass; every row is converged (800 against 1600 steps). Numbers are [computed] unless tagged; rows A and B rest on L2 readings, so the result is **partial** (FRAMEWORK section 4).

## 1. Gates (1307.3536, eq. 61 and the reference point)

| gate | value | target ± tolerance |
|---|---|---|
| λ(M_Pl), reference | −0.014361 | −0.0143 ± 0.0001 |
| dλ/dM_t per GeV | −0.006489 | −0.0066 ± 0.0007 |
| Δλ for Δα_s = 0.0007 | +0.001856 | +0.0018 ± 0.0002 |
| dλ/dM_h per GeV | +0.002811 | +0.0029 ± 0.0003 |

## 2. The meter

| row | top mass (pole) | D_obs | σ_D | z | in budgets B | four-loop y_t (not primary) |
|---|---|---|---|---|---|---|
| A: Monte Carlo mass 172.60 ± 0.27 as pole | 172.600 | +0.0105 | 0.0030 | 3.5 | 5.5 | +0.0093 ± 0.0030 |
| A′: as A, + 0.5 GeV interpretation (a choice) | 172.600 | +0.0105 | 0.0044 | 2.4 | 5.5 | +0.0093 ± 0.0044 |
| B: MS-bar mass from the cross section, 162.5 +2.1 −1.5 | 172.268 | +0.0083 | 0.0124 | 0.7 | 4.4 | +0.0072 ± 0.0123 |
| reference, 1307.3536 inputs | 173.34 | +0.0144 | — | — | — | — |

Forecast (scenario): with the top mass known to 0.1 GeV, σ_D = 0.0026 with α_s as today (today's D_obs would be 4.1σ) and 0.0010 with α_s to ± 0.0001 (10σ).

**Decision rule (PLAN.md section 5):** z(A) ≥ 2 and z(A′) ≥ 2 → priority to P4, P9 and P10. Rows A and B do not differ by more than one σ_D.

## 3. Reading

If λ(M_Pl) = 0 holds and the Monte Carlo mass is the pole mass to within 0.5 GeV, the desert must supply a positive transfer of about +0.010, five budgets. That is the charter's estimate (+0.009 ± 0.005, CHARTER section 3) with a smaller error, because the PDG 2026 average (0.27 GeV) is more precise than the 0.75 GeV the charter used. The four-loop term in y_t lowers D_obs by 0.0012 (0.4σ), so the conclusion does not hang on it.

The meter's strength rests entirely on the top-mass definition. The mass from the cross section, which has a clean definition, gives the same central value (+0.008) but an error four times larger (z = 0.7). The 2σ-plus reading is therefore a statement about the Monte Carlo mass.

## 4. What this does not show

It does not test λ(M_Pl) = 0. It does not say what supplies D: bosons with a positive transfer are needed (fermions make it worse, CHARTER section 3), but which one is for P3, P4, P9 and P10.
