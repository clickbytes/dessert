# P10 plan: do the conditions F1 and F2 narrow SMASH?

Written 2026-12-07, after P3 and P7 closed, before any run of this study. F1: λ(M_Pl) = 0. F2: β_λ(M_Pl) = dλ/d ln μ at M_Pl = 0.

## 1. The model as the instrument sees it

SMASH (1608.05414, 1610.01639; read at L2): V = λ_H(H†H − v²/2)² + λ_σ(|σ|² − v_σ²/2)² + 2λ_Hσ(H†H − v²/2)(|σ|² − v_σ²/2). Below the radial mass m_ρ the Higgs quartic is λ̃_H = λ_H − δ, δ = λ_Hσ²/λ_σ (PRL sec. IV); stability needs λ̃_H > 0 below m_ρ, i.e. m_ρ below the Standard Model instability scale Λ_I; "λ_Hσ ≲ 10⁻⁵ at low scales" (JCAP sec. 5), so the portal's running terms (∝ λ_Hσ²) are below 10⁻¹⁰ and are dropped. **For the meter SMASH is a tree-level jump +δ at m_ρ** (the instrument of P2, option M_J), plus heavy neutrinos, which P3 showed only lower D.

## 2. Computation

Inputs: P7 row A (M_t 172.60, M_h 125.20, α_s 0.1180, M_W 80.3692); `extended.run`, 2000 steps, CPU.
- Λ_I: the first scale where λ_SM < 0 (`engine.run`, `mu_cross`), at row A and over 20,000 draws of P7's input errors (seed 13): median and 68 % interval.
- F1: for m_ρ on 25 log-spaced values from 10⁸ GeV to Λ_I(row A), the δ that gives λ(M_Pl) = 0 (bisection on [0, 0.1]).
- F2: β_λ(M_Pl) for the Standard Model and for each F1 point, from `sm.beta` at the end state (three loops; ×2 to go from ln μ² to ln μ). Its spread over the input draws (Standard Model only) gives a scale σ_β.

## 3. Gates

| # | gate | source | target | tolerance | why |
|---|---|---|---|---|---|
| 1 | λ(M_Pl) at the reference point of 1307.3536 | 1307.3536 | −0.0143 | 0.0001 | the engine |
| 2 | log₁₀ Λ_I/GeV at M_t 172.57, M_h 125.20, α_s 0.1180, M_W 80.3692 | SEED: iteration 159 (4.49 × 10¹⁰ GeV) | 10.652 | 0.05 | same engine and matching as SEED's iteration 159 |

## 4. Decision rule (fixed now)

Count: free parameters that reach the meter (λ_Hσ, λ_σ, v_σ, entering as δ and m_ρ) against conditions.
- If |β_λ(M_Pl)| at every F1 point differs from the Standard Model value by less than σ_β, F2 is **not a condition on SMASH** (it constrains only the Standard Model inputs); F1 fixes δ as a function of m_ρ; v_σ (hence the axion mass) stays free → **negative: F1 and F2 do not narrow SMASH.**
- If the jump moves β_λ(M_Pl) by more than σ_β, the F1 + F2 solution (δ, m_ρ) is reported, and P10 states what it implies for v_σ given λ_σ (it does not seal anything without a review).
- The upper end of the m_ρ window is reported against Λ_I: if it equals Λ_I it is the Standard Model's instability scale, an input (SEED iteration 159), not a prediction.

## 5. What this does not decide

Whether SMASH is right; the axion abundance; inflation in SMASH. The SMASH notes are L2; nothing here is sealed.
