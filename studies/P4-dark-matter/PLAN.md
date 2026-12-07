# P4 plan: can a thermal Higgs-portal singlet be all of dark matter, be allowed, and fill the meter?

Written 2026-12-07, after P3 and P7 closed, before any run of this study. Model: a real singlet with Z2 (no vacuum value), house convention ½ λ_hS S²|H|² + ¼ λ_s S⁴, λ_s = 0.1 at M_S (as P3 G1).

## 1. Ingredients

- **Meter.** D(m_S, λ_hS) = λ(M_Pl) − λ_SM(M_Pl) with `extended.run` (validated in P2), inputs of P7 row A (M_t 172.60, M_h 125.20, α_s 0.1180, M_W 80.3692), 2000 steps. D_obs = +0.0105 ± 0.0030 (P7, [computed]). λ_fill(m_S) is the λ_hS with D = D_obs (bisection on [0, 1.5], 40 steps); λ_fill± give D_obs ± σ_D.
- **Relic line** (1306.4710 sec. III, L3): log₁₀ λ_rel = −3.63 + 1.04 log₁₀(m_S/GeV), for m_S from 70 GeV to 5 TeV (the paper's scan; above m_h/2).
- **Cross section** (1306.4710 eq. 23, L3): σ_SI = (λ_hS² f_N²/4π) μ² m_N²/(m_h⁴ m_S²), f_N = 0.30, m_N = 0.93895 GeV, m_h = 125.20 GeV, μ = m_N m_S/(m_N + m_S); converted from GeV⁻² to cm² with `scipy.constants` (ħc).
- **Fraction.** If λ_fill > λ_rel the singlet is a fraction f_rel = (λ_rel/λ_fill)² of dark matter (freeze-out with ⟨σv⟩ ∝ λ_hS², away from the resonance: **[arithmetic], an approximation stated here**); the limit applies to f_rel σ_SI (1306.4710 eq. 24), which then equals σ_SI(λ_rel). If λ_fill < λ_rel the singlet overcloses the universe: excluded by the relic density.
- **Limit** (2410.17036, L2): the text prints only the minimum, 2.2 × 10⁻⁴⁸ cm² at 40 GeV. Above 40 GeV a limit on σ_SI grows at most linearly with m_S (the number density falls as 1/m_S while the WIMP-nucleus reduced mass and the recoil spectrum within the window can only grow), so **σ_lim(m_S) ≤ 2.2 × 10⁻⁴⁸ cm² × (m_S/40 GeV)** [arithmetic]. Using the right-hand side makes the limit weaker than the real one: an exclusion found with it holds a fortiori; an allowance found with it does not, and must then be checked against the curve.

## 2. Statistic

R(m_S) = σ_eff(m_S)/σ_lim,bound(m_S), with σ_eff = f_rel σ_SI(λ_fill) on 60 log-spaced masses from 70 GeV to 5 TeV; also with λ_fill± (the meter's ±1σ). Reported: min R over the masses, the mass where it occurs, and R at 795 GeV (the point of 1407.6015 that makes λ(M_Pl) = 0).

## 3. Gates

| # | gate | source | target | tolerance | why |
|---|---|---|---|---|---|
| 1 | λ_rel at 795 GeV from the fit | 1407.6015 (its table 2 point κ 0.239 "lies on the relic-density line") | 0.239 | 0.024 | the fit is approximate (no accuracy printed); 10 % |
| 2 | λ(M_Pl) at the 1407.6015 point M_S 795, κ 0.239, λ_S 0.389 (their convention), their table-1 inputs, through this study's code | 1407.6015 | 0 | 0.0005 | the P2 gate, re-run here |

## 4. Decision rule (fixed now)

- min R (central λ_fill) > 1 → **negative**: no thermal Z2 singlet between 70 GeV and 5 TeV can be all or part of dark matter and fill the meter; recorded with the factor min R as a lower bound.
- min R ≤ 1 at some mass → the window is named; it is not claimed allowed until the real LZ curve is read (the bound is conservative the other way), and nothing is sealed from it in this study.
- Overclosure (λ_fill < λ_rel) at a mass is reported as excluded by the relic density.

## 5. What this does not decide

Masses below 70 GeV or above 5 TeV; non-thermal histories; λ_s other than 0.1; the singlet with a vacuum value (P9); other dark-matter candidates.
