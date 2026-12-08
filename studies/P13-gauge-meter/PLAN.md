# P13 plan: a target for the gauge meter, the top mass of asymptotic safety

Written 2026-12-09, before any run of this study, after reading 1803.04027 and 1707.01107 in full (notes in `literature/`, L3). Programme BIG UNKNOWN, item 3.D (decision 0016).

## 1. Why the question of the idea had to change

The idea (README) asked how much a resident shifts α_s(M_Z), α(0) and m_e/m_p. Those are measured inputs: a resident above M_Z changes the running **above** its mass, so it changes the couplings near the Planck scale, not the low-energy values. A gauge meter therefore needs a condition at the top, as the top-mass meter has λ = 0. The reading found one with a mechanism: asymptotically safe gravity above M_Pl (1803.04027). There the hypercharge coupling sits at a fixed point, g_Y*² = 16π² f_g / b_{0,Y}, and the Yukawas follow a critical trajectory that starts at their fixed point (eq. 4) in the far ultraviolet and is pulled down to M_Pl by the growing g₂ and g₃; "the Yukawa couplings are fixed uniquely at M_Planck". So y_t(M_Pl) is a function of g_Y, g₂, g₃ at M_Pl and of f_y, and f_y is fixed by the bottom Yukawa being small. That gives a top mass from the gauge couplings: a second meter. Every resident with hypercharge or colour moves g_Y, g₂, g₃ at M_Pl and the coefficients b_i above it, and so moves that top mass.

A check before this plan (scratch, not a result): putting y_t(M_Pl) = y_t* directly gives y_t(173 GeV) ≈ 0.75, against the paper's 0.965; following the critical trajectory as the paper describes gives 0.9644. The plan uses the critical trajectory.

## 2. Instrument

- **Above M_Pl** (one loop, the paper's eqs. 1 and 3 with f_g, f_y constant; transition sharp at M_tr = 10¹⁹ GeV): g₂, g₃ are run up from their values at M_tr over 1000 e-folds (they fall towards zero, the free fixed point); g_Y is held at g_Y*; then the whole system is run down from there to M_tr, starting y_t, y_b at their eq.-4 values. The result y_t^crit(M_tr) is the target. Steps: 5000 each way, checked against 10000.
- **Below M_Pl** the repository's three-loop instrument (`engine`, `matching`, row A inputs of P7): it gives g₁, g₂, g₃, y_t at M_tr as functions of M_t.
- **f_g** = b_{0,Y} g_Y(M_tr)² / (16π²), so that the measured g_Y at M_tr is the fixed point (g_Y = √(3/5) g₁). **f_y** from y_b*² = s: f_y = 3s/(8π²) − 3 f_g (2Y_Q² + 3Y_b² − Y_t²)/(2 b_{0,Y}), with s₀ the value of y_b*² in the paper's own set-up (f_g = 9.7 × 10⁻³, f_y = 1.188 × 10⁻⁴) and s varied over 0 to 4 s₀ as a systematic.
- **M_t^AS**: the top pole mass at which y_t from the three-loop instrument at M_tr equals y_t^crit(M_tr), by secant iterations to 0.001 GeV.

## 3. Gates (the paper's one-loop set-up, source 1803.04027)

| # | gate | target | tolerance |
|---|---|---|---|
| 1 | g_Y(173 GeV) from g_Y* with f_g = 9.7 × 10⁻³, one-loop Standard Model below 10¹⁹ GeV | 0.358 | 0.002 |
| 2 | y_t(173 GeV) on the critical trajectory with f_g = 9.7 × 10⁻³, f_y = 1.188 × 10⁻⁴, one loop throughout; g₂, g₃ at 10¹⁹ GeV from row A run up at one loop | 0.965 | 0.005 |

## 4. Statistic and variants

- M_t^AS at central inputs; its error from 500 draws of (M_h, α_s, M_W, δy_t) of P7 (seed 13); s at 0, s₀, 4 s₀; M_tr at 10¹⁹, 1.22 × 10¹⁹ and 2.435 × 10¹⁸ GeV.
- Beside it: FOUNDATION's 170.97 and rows A (172.60 ± 0.27), C (172.81 ± 0.26). The paper's own one-loop chain (178 GeV in its text) is not recomputed.
- **Residents** (one-loop Δb above their mass M, at M = 10³, 10⁶, 10¹⁰ GeV; Δb = (Δb₁, Δb₂, Δb₃), b₁ in SU(5) normalisation): Ξ₁ (1,3)₁ complex scalar (3/5, 2/3, 0); 𝒮₁ (1,1)₁ (1/5, 0, 0); Ξ (1,3)₀ real scalar (0, 1/3, 0); SMASH quark (3,1)₋₁/₃ Dirac (4/15, 0, 2/3); singlet 𝒮 (0, 0, 0) as control. Their effect enters three ways: 1/g_i² at M_tr shifted by −Δb_i ln(M_tr/M)/(8π²); y_t(M_tr) from the three-loop instrument shifted by the difference of two one-loop runs of y_t (with and without the resident) from M to M_tr; the b_i above M_tr raised by Δb_i (b_{0,Y} by (5/3)Δb₁). Reported: ΔM_t^AS. The resident's own Yukawa or quartic couplings are not included.

## 5. What each outcome will mean (fixed now)

- **The meter sees a resident** if |ΔM_t^AS| > 0.5 GeV at some tried mass; it is blind to it otherwise.
- If |M_t^AS − 172.60| < 2σ_tot (σ_tot: draws, the spread over s, and 0.27 in quadrature): asymptotic safety agrees with the measured top mass in the Standard Model, and it disagrees with FOUNDATION's 170.97 unless a resident moves one of them.
- If M_t^AS is off by more than 2σ_tot: the residents whose ΔM_t^AS has the sign that closes the gap are favoured under asymptotic safety, and the mass at which one closes it is a candidate prediction, to be sealed only with the owner.
- Every reading is conditional on asymptotic safety with constant f_g, f_y and a sharp transition, which is a hypothesis, not a measurement.

## 6. Not decided here

Whether asymptotic safety is right; computed values of f_g, f_y; two-loop terms above M_Pl; the residents' own couplings.
