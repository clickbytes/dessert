# P23 report: no second condition can be read from a two-term grammar

Plan frozen at `050ef51d4219` and committed (14dd613) before the run; CPU float64, 16 processes for the search. All three gates pass: λ = 0 is found invariant; its root at 1.22 × 10¹⁹ GeV is 170.972 GeV against E1's 170.97 ± 0.03; the 1000 fake universes reproduce the coverage exactly. Converged: doubling the steps moved no prediction by more than 0.0005 GeV. Numbers are [computed] from `output.txt`; every invariant prediction is in `predictions.csv` (6715 rows).

## 1. Result

| quantity | value |
|---|---|
| candidates tried | 44,480 (20 single terms, 44,460 pairs) |
| invariant predictions (a top mass at which the relation holds at all 40 scales within 0.27 GeV) | 6715, from 6480 candidates |
| distinct predictions (0.02 GeV) | 822; trial penalty log₂ 822 = 9.68 bits |
| **coverage of 160 to 185 GeV within 2 × 0.27 GeV** | **1.0000** |
| hits against row A (172.60 ± 0.27) / row C (172.81 ± 0.26) | 475 / 422 |
| best hit | +5.04 bits before trials, **−4.64 bits after** |
| λ = 0 | predicts 170.942 GeV, drift over the window 0.035 GeV (the known gap: it misses the measured mass) |

The best hits read like discoveries: λ + ½ y_t⁴ = 0 predicts 172.80 ± 0.16 GeV, g₁²λ + (1/14) g₃⁴ = 0 predicts 172.84, λ + (4/9) y_t⁴ = 0 predicts 172.57. There are hundreds of them, and every top mass from 160 to 185 GeV has one.

## 2. Decision (plan, section 7)

**Coverage > 0.05: the grammar predicts so many top masses that landing on the measured one means nothing.** Space A at two terms cannot single out the top mass. A three-term grammar can only cover more, so it is not run. As far as this grammar can tell, the core of FOUNDATION is one condition, λ = 0.

## 3. Reading

- **Why every mass is covered.** Near the Planck scale λ is small (about −0.01) and passes through zero as the top mass falls by 1.7 GeV, while the other couplings barely run. Any relation λ = −r·m(x), with m a positive monomial and r one of 117 ratios, holds at some nearby top mass, and with 0.27 GeV of tolerance the 822 distinct predictions overlap everywhere. The drift test does not thin them, because all couplings other than λ are almost constant across two decades of scale.
- **The trap, measured.** This is the trap "any number is a seed" (SEED `docs/seed-function.md` line 19) in numbers: a formula search over 44,480 short relations hits the measured top mass 475 times; a random top mass would have been hit as often (fake universes: 100 %).
- **The two lines of rule 7.** What it excludes: a two-term relation among (g₁², g₂², g₃², y_t², λ) with group-theory coefficients as evidence for a second condition near M_Pl. What would have to be true for a positive result: a grammar whose predictions cover a small fraction of the range, which needs either far fewer candidates (a principle that picks the relation before the search) or a much more precise top mass (how much a ± 0.05 GeV top mass would lower the coverage was not computed).

## 4. What this does not show

That no second condition exists: only that this grammar cannot show one. Relations among masses and mixings (space B); relations stated at one scale; other hidden inputs (M_h, α_s).
