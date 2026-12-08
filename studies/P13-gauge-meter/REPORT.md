# P13 report: asymptotic safety puts the top at 182 GeV; the residents move it by at most a few GeV

Plan frozen at `ea1fd06b00c5` and committed (195b1ea) before the run; CPU float64. Both gates pass: the paper's one-loop set-up gives g_Y(173 GeV) = 0.3580 (target 0.358) and y_t(173 GeV) = 0.9644 (target 0.965) on the critical trajectory. Converged: doubling every step count moved M_t^AS by less than 0.001 GeV. Numbers are [computed] from `output.txt`.

## 1. Result

| quantity | value |
|---|---|
| **M_t^AS** (gauge couplings at 10¹⁹ GeV from the three-loop instrument; critical trajectory above) | **182.25 GeV** |
| error from inputs (500 draws) / from the bottom Yukawa (s from 0 to 4 s₀) | 0.56 / 0.01 GeV |
| transition at 1.22 × 10¹⁹ / 2.435 × 10¹⁸ GeV | 182.39 / 181.27 GeV |
| against row A (172.60 ± 0.27) | +9.6 GeV, **15.4 σ_tot** |
| FOUNDATION (λ(M_Pl) = 0) | 170.97 GeV |

The 182 GeV agrees with the paper's own two-loop retrodiction ("M_t=182 GeV", 1803.04027), reached here by a different route (three loops below M_Pl, couplings from data), which is a cross-check of the method rather than a new number.

Residents (shift of M_t^AS in GeV at M = 10³ / 10⁶ / 10¹⁰ GeV):

| resident | Δb (b₁, b₂, b₃) | shifts | sees it |
|---|---|---|---|
| Ξ₁ (1,3)₁ | 3/5, 2/3, 0 | +0.64 / −0.03 / −0.81 | yes |
| 𝒮₁ (1,1)₁ | 1/5, 0, 0 | −0.31 / −0.41 / −0.55 | yes |
| Ξ (1,3)₀ | 0, 1/3, 0 | +0.67 / +0.52 / +0.36 | yes |
| SMASH quark (3,1)₋₁/₃ | 4/15, 0, 2/3 | +4.32 / +2.47 / +1.06 | yes |
| singlet 𝒮 (control) | 0 | 0 / 0 / 0 | no |

## 2. Decision (plan, section 5)

- **The meter sees every charged resident** (|ΔM_t^AS| > 0.5 GeV) and is blind to the singlet, as it must be. This is the "second meter" the idea asked for: it responds to colour and hypercharge, where the top-mass meter of P7 responds to the Higgs portal.
- **But the meter itself misses by 9.6 GeV (15σ).** Residents that lower M_t^AS are favoured: 𝒮₁ at any mass, Ξ₁ at high mass; the largest lowering found is 0.8 GeV. No single resident of the ledger closes the gap, so **no closing mass exists and nothing is proposed for sealing**. The coloured SMASH quark moves it the wrong way (up to +4.3 GeV).
- Under the hypothesis as tested (one-loop transplanckian flow with constant f_g, f_y and a sharp transition at M_Pl), the measured top mass is excluded at 15σ, with or without one resident. To close it one needs about a dozen hypercharged states of the 𝒮₁ kind, or a different gravitational sector (f_g, f_y scale-dependent, a smooth transition, two-loop terms above M_Pl), which this study does not compute.

## 3. Reading

- The two meters now point in opposite directions. FOUNDATION (λ = 0) wants the top 1.6 GeV lighter than measured; asymptotic safety in this simple form wants it 9.6 GeV heavier. The measured value lies between them.
- The size is the lesson: the systematic of the gravitational model (the paper's own one- versus two-loop: 178 versus 182 GeV; the regulator dependence "up to 60%" in 1707.01107) is several GeV, larger than every resident's shift except the coloured quark's. As a meter of residents this one is far less precise than the λ-meter until the gravitational sector is computed, not fitted.
- What it excludes: the simple asymptotic-safety set-up of 1803.04027 with the Standard Model plus one ledger resident. What would have to be true for it to work: a gravitational sector whose flow lowers y_t(M_Pl) by about 7 % (0.434 → about 0.40; estimate from y_t ∝ M_t, not run).

## 4. What this does not show

That asymptotic safety is wrong (only this one-loop form with constant f's); anything about residents without colour or hypercharge; the residents' own couplings.
