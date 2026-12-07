# P9 plan: can one resident do the work?

Written 2026-12-07, after P3 and P7 closed, before any run of this study (P4 and P10 were running, their results not yet seen).

## 1. The count (fixed now, before any number)

A single resident predicts only if it must meet at least as many conditions as it has free parameters that reach those conditions.

| candidate | free parameters reaching the conditions | conditions it can be asked to meet | count |
|---|---|---|---|
| Z2 singlet, no vacuum value | m_S, λ_hS (λ_s weak: fixed 0.1) | F1 (fills the meter, D = D_obs), all of dark matter (relic line), [F2] | 2 vs 2 → a point (m*, λ*) |
| singlet with a vacuum value | M_S, λ_hS, λ_s, v_s | F1, [F2], [a strong phase transition: not computed] | 4 vs 1 → no point |
| PQ field + neutrinos (SMASH) | λ_Hσ, λ_σ, v_σ | F1, [F2] | P10 |
| a known, unmeasured property (Higgs self-coupling, Majorana nature) | — | it adds nothing to D in the Standard Model | not a resident for the meter |

F2 is in brackets: whether a resident can move β_λ(M_Pl) is computed here (part B) and in P10.

## 2. Computation

Inputs: P7 row A (M_t 172.60, M_h 125.20, α_s 0.1180, M_W 80.3692); `extended.run`, 2000 steps, CPU; D_obs = +0.0105 ± 0.0030 (P7).
- **A. The Z2 point.** On m_S ∈ [70, 5000] GeV: λ_fill(m_S) (D = D_obs; bisection on [0, 1.5], a non-finite point counted as above the target) and λ_rel(m_S) = 10^(−3.63 + 1.04 log₁₀ m_S) (1306.4710, L3). m* is where they cross (bisection in log m_S); the same for D_obs ± σ_D. At m*: σ_SI (1306.4710 eq. 23, f_N 0.30, m_N 0.93895, m_h 125.20) and the ratio R to the conservative LZ bound 2.2 × 10⁻⁴⁸ cm² × m*/40 GeV (as in P4's plan).
- **B. F2 for the singlet with a vacuum value.** λ_s = 0.1; for M_S on 15 log-spaced values from 10³ to 10¹⁶ GeV, the λ_hS that gives λ(M_Pl) = 0 (running plus the jump λ_hS²/4λ_s; bisection on [0, 0.5]), and β_λ(M_Pl) there (`sm.beta`, ×2), against the Standard Model β_λ(M_Pl) and its spread σ_β over 20,000 draws of P7's inputs (seed 17).

## 3. Gates

| # | gate | source | target | tolerance | why |
|---|---|---|---|---|---|
| 1 | λ(M_Pl) at the 1407.6015 point M_S 795, κ 0.239, λ_S 0.389, their inputs | 1407.6015 | 0 | 0.0005 | the singlet instrument (P2) |
| 2 | relic-line λ_hS at 795 GeV against the 1407.6015 point on the line | 1407.6015 | 0.239 | 0.024 | the relic fit (as P4) |

## 4. Decision rule (fixed now)

- A: if R(m*) > 1 (also at the ±σ_D ends), the one Z2 singlet that is all of dark matter and fills the meter is excluded by at least R: H_1's sharpest candidate fails. If R ≤ 1 somewhere, the point is named and not sealed until the real LZ curve is read.
- B: if every |β_λ(M_Pl) − β_SM| < σ_β, F2 is not a condition on the singlet with a vacuum value, which then predicts nothing.
- If both are negative and P10 is negative, P9 records: **no single resident among those counted predicts a number that survives today's data.**

## 5. What this does not decide

A strong electroweak phase transition, collider limits on mixing (no v_s is fixed, so no mixing angle is predicted), and residents not in the table.
