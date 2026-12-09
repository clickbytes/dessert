# P22 report: the gap without the Monte Carlo mass

Plan frozen at `1d3595f321b7` and committed (466a6f6) before the run; CPU float64, P7's instrument and seed. All five gates pass (P7's four, unchanged values; row A reproduces P7's D_obs exactly). Every row converged (800 against 1600 steps). Numbers are [computed] from `output.txt`; the top masses are [cited, L3] from `literature/2603.28865.md`.

## 1. The meter

| row | top pole mass (GeV) | D_obs | σ_D | z | budgets | bits, populated against empty |
|---|---|---|---|---|---|---|
| A (P7, Monte Carlo mass) | 172.60 ± 0.27 | +0.0105 | 0.0030 | 3.47 | 5.5 | +6.7 |
| **C (2603.28865, headline)** | 172.81 ± 0.26 | **+0.0118** | 0.0030 | **3.96** | 6.2 | +9.3 |
| C′ (same paper, NNLO) | 172.31 ± 0.25 | +0.0086 | 0.0029 | 2.93 | 4.5 | +4.2 |
| C″ (C with the spread of the paper's settings) | 172.81 ± 0.50 | +0.0118 | 0.0041 | 2.91 | 6.2 | +4.6 |
| AC (A and C as independent) | 172.71 ± 0.19 | +0.0112 | 0.0028 | 4.06 | 5.9 | +9.8 |
| C with the paper's α_s 0.1204 ± 0.0007 | 172.81 ± 0.26 | +0.0056 | 0.0025 | 2.21 | 2.9 | +1.3 |

The four-loop term in y_t lowers every D by 0.0012, as in P7.

## 2. Decision (plan, section 5)

**z(C) ≥ 2 and z(C″) ≥ 2: the gap does not depend on the Monte Carlo mass.** A pole mass read from cross sections, with no direct measurement as input, gives a larger D than the Monte Carlo mass. H2, the hypothesis that the gap is a bias of the Monte Carlo read-out, loses its main support: the read-out question moves to the theory of the cross section (C′ against C is the toponium and electroweak correction, 0.5 GeV) and to α_s.

## 3. Reading

- **No row reaches 10 bits.** The highest, AC, gives 9.8 bits, under the bar and under an assumption (independence of A and C) that overstates it: both rest on the same LHC tt̄ events. These bits also omit E1's non-perturbative 0.3 GeV and treat λ(M_Pl) = 0 as exact; P21, which carries the full budget, gives about 2.6 bits for the same kind of data. No claim is made (decision 0016).
- **α_s is now the lever.** With the world average (0.1180) row C reads z = 4.0; with the α_s that the same paper fits at NNLO (0.1204) it reads z = 2.2 and 1.3 bits. Taking a top mass from a fit and α_s from elsewhere mixes inputs; the paper's α_s for its headline setting is not given. An α_s of 0.1204 is 2.7σ above the world average.
- The spread of the paper's own settings (0.86 GeV for one distribution) is three times its quoted error; with it (C″) the reading falls back to z = 2.9.

## 4. What this does not show

That λ(M_Pl) = 0; what fills D; the correlation between A and C; the joint m_t–α_s posterior of 2603.28865, which would replace the variant above.
