# P17 plan: the meter read with a pole mass that does not use the Monte Carlo mass

Written 2026-12-08, before any run of this study, after reading arXiv 2603.28865 in full (note `literature/2603.28865.md`, L3). Programme BIG UNKNOWN, item 3.A (decision 0016). The instrument and its gates are those of P7, unchanged.

## 1. Why

P7 found D = +0.0105 ± 0.0030 (3.5σ) from the Monte Carlo mass taken as the pole mass, and said that the reading "rests entirely on how the top mass is defined". 2603.28865 determines the pole mass from differential tt̄ cross sections with no direct mass measurement as input. It is the first precise reading of the meter that does not pass through the Monte Carlo mass.

## 2. Rows

| row | top pole mass | source |
|---|---|---|
| C | 172.81 ± 0.26 GeV | 2603.28865, abstract and table 4.4 (aN3LO evolution, NLO QED, EW, toponium) |
| C′ | 172.31 ± 0.25 GeV | the same paper at NNLO with missing-higher-order uncertainties (sections 4.2, 5) |
| C″ | 172.81 ± 0.46 GeV | row C with the spread of the paper's own settings added: half the range 171.95 to 172.81 GeV of table 4.4 (m_tt̄ row), 0.43 GeV, in quadrature; **a choice**, stated before the run |
| A | 172.60 ± 0.27 GeV | P7 row A, repeated with the same seed as a control |
| AC | inverse-variance mean of A and C, 172.70 ± 0.19 GeV (arithmetic) | treats the two as independent: C has no direct mass as input; the shared data (LHC tt̄ events) are not modelled |

Common inputs, matching, running, draws (20,000, seed 7), theory errors and the four-loop variant: exactly as P7 (`studies/P7-meter/PLAN.md`, sections 1 and 2). α_s(M_Z) = 0.1180 ± 0.0009 (PDG 2026), not the value fitted in 2603.28865 (0.1204 in its NNLO fit; not given for row C); reported as a variant: row C with α_s = 0.1204 ± 0.0007.

## 3. Statistic

D = −λ_SM(M_Pl), its σ_D and z, for each row (P7, section 1). In addition, for each row, the Bayes factor in bits of "D flat in [0, 0.03]" (the programme's prior for a populated desert) against "D = 0" (an empty desert with FOUNDATION), with a Gaussian likelihood of width σ_D:

bits = log₂ [ (1/0.03) ∫₀^0.03 N(D_obs; D, σ_D) dD / N(D_obs; 0, σ_D) ].

## 4. Gates

The four gates of P7 (1307.3536, eq. 61 and the reference point), same targets and tolerances. A fifth: row A reproduces P7's D_obs = +0.010471 to 10⁻⁶ (same seed, same code path; source: SEED: definition).

## 5. Decision rule

- If z(C) ≥ 2 and z(C″) ≥ 2: the gap does not depend on the Monte Carlo mass; hypothesis H2 (a biased Monte Carlo read-out) loses its main support, and the meter is read as a property of the pole mass.
- If z(C′) < 2 while z(C) ≥ 2: the gap depends on the theory settings of the cross-section fit (mainly the toponium correction); the read-out question moves from the Monte Carlo mass to the cross-section theory.
- If z(C) < 2: the gap is a property of the Monte Carlo mass; H2 is strengthened.
- Whatever the outcome, no claim of 10 bits or more is made without the owner (decision 0016).

## 6. What this does not decide

It assumes λ(M_Pl) = 0. It does not model the correlation between rows A and C through shared events, nor the α_s that 2603.28865 fits together with m_t.
