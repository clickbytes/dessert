# 0010: GAMBIT's Higgs quartic is twice ours, read at L3 and checked by computation

Date: 2026-12-07. Written by the assistant while executing the owner's map (node A2). It completes decision [0009](0009-gambit-higgs-quartic.md) and changes no closed study.

## Finding

1. **Reading, L3.** 1806.11281 was read in full ([note](../literature/1806.11281.md)). Eq. 1 writes ½λ_h|H|⁴, which makes λ_h(GAMBIT) = 2 λ(house). The paper's Sec. 4.2 is inconsistent with this: it writes V ≈ ¼λ_h|H|⁴ and uses B = 8π²/(3|λ_h|). The reading alone therefore leaves a doubt.
2. **Check by computation [computed, diagnostic; not a result of any study].** 1705.07931 §4.4 (L3) prints the Standard Model minimum for its inputs: "−0.037631 at 2.514×10^17 GeV". The `engine` of this repository was run with M_h = 125.09 GeV and α_s = 0.1181 (the central nuisance values of 1806.11281, Sec. 4.7), and M_t was solved for so that λ_min takes each candidate value:
   - if λ_GAMBIT = 2λ, λ_min = −0.018815 needs M_t = 173.81 GeV, and the minimum then sits at 2.29 × 10^17 GeV;
   - if λ_GAMBIT = λ, λ_min = −0.037631 needs M_t = 176.59 GeV, and the minimum then sits at 7.9 × 10^16 GeV.

   GAMBIT's printed scale, 2.514 × 10^17 GeV, matches the first case within 10 %; the second is off by a factor of 3. The first case also needs an M_t within 0.6σ of the likelihood GAMBIT used (173.34 ± 0.76 GeV); the second needs 4.3σ.
   Command (run on 2026-12-07): `engine.run(matching.start(M_t, 125.09, 0.1181, 80.385), M_t, device="cpu")`, with M_t found by bisection.

**Conclusion: λ_h(GAMBIT) = 2 λ(house).** This rests on eq. 1 read at L3 and on the scale of the printed minimum. The attempt-1 factor of 2.05 in P2 is explained to within 3 %.

## What follows

Gates 6 to 8 of attempt 1 of P2 can be restored only in a new study with its own frozen plan, comparing λ_GAMBIT / 2 with ours. P2 is closed and stays closed. Whether to open that study is the owner's choice. The model file of FlexibleSUSY was still not found (decision 0009, addendum).
