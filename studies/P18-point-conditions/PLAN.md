# P18 plan: is there a condition among the couplings near the Planck scale other than λ = 0?

Written 2026-12-08, before any run of this study. Programme BIG UNKNOWN, space A (brief, section 8; decision 0016). It is the honest form of "permute formulas until our universe comes out": the formulas come from a grammar fixed here, every one is tried and counted, the top mass is hidden and must be predicted, and the chance of a hit is measured by how much of the possible top masses the whole grammar covers.

## 1. Question

Does a relation F(x) = 0 among the five couplings x = (g₁², g₂², g₃², y_t², λ), a sum of at most two terms from the grammar below, hold at every scale of the window 10¹⁷ to 1.22 × 10¹⁹ GeV for one and the same top mass, and is that top mass the measured one, more often than the grammar's own coverage allows by chance?

## 2. Instrument and inputs

- `dessert.engine.run` on CPU in float64 (three loops, `dessert.sm`), `dessert.matching.start` (1307.3536) as in P7. g₁ in SU(5) normalisation.
- The top pole mass is **hidden**: a grid M_t = 160.00 to 185.00 GeV in steps of 0.02 GeV (1251 points). The other inputs at their central values: M_h 125.20, α_s 0.1180, M_W 80.3692 (P7).
- Running: from μ = M_t to 10¹⁷ GeV in 800 steps, then through the 40 window scales (log-spaced, 10¹⁷ to 1.22 × 10¹⁹ GeV) in 4 steps each. Convergence: doubling every step count must move every reported prediction by less than 0.02 GeV.

## 3. Grammar (fixed here)

- 20 monomials: the 5 variables and their 15 products of degree two.
- Coefficient magnitudes, 14 values: 1, 2, 3, 4, 6, 7, 1/2, 1/3, 3/4, 4/3, 3/8, 3/16, 19/6, 41/10 (the set frozen in `../big-unknown/PLAN.md` section 3, read 2026-12-08: group factors and one-loop coefficients of the Standard Model).
- A relation is c₁m₁ = 0 or c₁m₁ + c₂m₂ = 0 with distinct monomials. Up to an overall factor it is m₁ = 0, or m₁ + r m₂ = 0 with r = ±a/b, a and b from the 14 values: 117 distinct magnitudes, 234 signed ratios. Candidates: 20 single terms and 190 × 234 = 44,460 pairs (raw count before reduction, 149,520, as in the brief).

## 4. Hit, invariance and prediction

- For each candidate and window scale, the roots in M_t of F(x(μ; M_t)) on the grid (sign changes, linear interpolation).
- **Invariant**: a top mass p such that at every one of the 40 scales there is a root within w = 0.27 GeV of p (the error of the measured top mass, P7 row A). Implemented by widening each scale's roots by ± 14 grid cells (0.28 GeV, the nearest grid width to w) and intersecting over the scales; each connected run of the intersection is one invariant prediction, at its midpoint, refined to the median over the scales of the root nearest the midpoint. Drift = the largest minus the smallest of those 40 roots.
- **Error of a prediction**: for every invariant prediction within 3 GeV of 172.60, 100 draws of (M_h, α_s, M_W, δλ, δy_t) from P7's distributions (seed 18) give σ_p. Elsewhere σ_p is not computed.
- **Hit**: |p − 172.60| < 2 σ_tot with σ_tot = (0.27² + σ_p²)^½ (row A, primary); also reported against row C of P17 (172.81 ± 0.26).

## 5. Null: the coverage of the grammar

- N_inv = the number of distinct invariant predictions (rounded to 0.02 GeV) in [160, 185] GeV.
- **Coverage** = the fraction of [160, 185] GeV within 2 × 0.27 GeV of some invariant prediction. It is the chance that a top mass drawn uniformly from the range is "predicted" by the grammar. Checked by 1000 fake universes: true top masses drawn uniformly (seed 1018), each searched against the same prediction set; the fraction with a hit must equal the coverage within 0.03.
- **Bits** of a hit k: log₂[25 GeV × N(172.60; p_k, σ_tot)], the likelihood of the measured mass under "relation k holds" against a top mass uniform over the range; the global score subtracts log₂ N_inv (trials).

## 6. Gates

| # | gate | source | target | tolerance |
|---|---|---|---|---|
| 1 | λ = 0 is found invariant (1 = yes) | SEED: definition | 1 | 0 |
| 2 | the root of λ(1.22 × 10¹⁹ GeV) = 0 on the grid, at central inputs (GeV) | SEED: E1 | 170.97 | 0.03 |
| 3 | fake-universe hit rate minus coverage | SEED: definition | 0 | 0.03 |

If a gate fails, nothing below is read.

## 7. What each outcome will mean (fixed now)

- **Claim**: some hit with bits − log₂ N_inv ≥ 10 and coverage < 0.001 → stop for the owner before anything else (decision 0016); seal nothing without them.
- **Coverage > 0.05**: the grammar predicts so many top masses that landing on the measured one means little. Space A at two terms cannot single out the top mass; a three-term grammar can only cover more, so it is **not** run (v0.3 is closed by this result). The core of FOUNDATION is then one condition, λ = 0, as far as this grammar can tell.
- **Coverage ≤ 0.05 and no claim**: the hits are listed as leads with their bits; a three-term run would need its own plan (GPU allowed for the search with a float64 recheck, decision 0016).
- The prediction of λ = 0 itself is reported: it is the known gap (E1 against the measured mass), not a new result.

## 8. Not decided here

Relations among other quantities (masses, mixings: space B); relations that hold only at one scale (excluded by design); hidden inputs other than M_t; whether any relation has a mechanism.
