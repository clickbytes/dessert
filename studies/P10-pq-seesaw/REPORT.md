# P10 report: SMASH and the meter

Plan frozen at `4700a1bd13ca`; `run.py` committed before the run. Both gates pass:
- λ(M_Pl) at the 1307.3536 reference point: −0.014361 against −0.0143 ± 0.0001;
- log₁₀ Λ_I at 172.57 GeV: 10.652 against SEED's 10.652 ± 0.05.

The run converged (7 × 10⁻¹⁴). Numbers [computed].

## 1. Results

- **Instability scale** at P7 row A: Λ_I = 4.0 × 10¹⁰ GeV. Over 20,000 draws of the inputs, log₁₀ Λ_I = 10.61 (16 to 84 %: 10.02 to 11.36). Only 0.01 % of the draws are stable up to M_Pl.
- **F1 alone.** A SMASH jump δ at m_ρ makes λ(M_Pl) = 0 for δ = 0.0112 (m_ρ = 10⁸ GeV) up to 0.0116 (m_ρ = Λ_I). Above Λ_I, λ is already negative before the jump, so the window ends there. That top is the Standard Model's own instability scale, an input (SEED iteration 159).
- **F2.** At every F1 point, β_λ(M_Pl) = +7.0 × 10⁻⁵, against +16.7 × 10⁻⁵ in the Standard Model (σ_β = 0.96 × 10⁻⁵). The shift is larger than σ_β, as in P9. It comes from λ(M_Pl) going to 0, not from the jump's position: it does not vary with m_ρ.

## 2. Decision

The plan's second branch applies: the F1 + F2 solution has to be reported. **There is none.** No m_ρ in the window brings β_λ(M_Pl) to 0, because it stays 7 σ_β above zero at every m_ρ. So F1 fixes only δ(m_ρ), and F2 adds no condition on SMASH's parameters. v_σ, and with it the axion mass, stays free. **Negative: F1 and F2 do not narrow SMASH.** (The plan anticipated this outcome under its first branch. It arrives here through the second, because the plan did not foresee a shift that is independent of the resident; this is added after the run.)

## 3. What this does not show

- Whether SMASH is right.
- The axion abundance.
- SMASH's own inflation.
- The running of λ_σ and λ_Hσ above m_ρ, which is negligible for λ_Hσ ≲ 10⁻⁵ (1610.01639, L2).
