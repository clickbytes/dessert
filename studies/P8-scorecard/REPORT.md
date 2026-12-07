# P8 report: the scorecard

Rule sealed in [`sealed/P8-scoring-rule.md`](../../sealed/P8-scoring-rule.md); plan frozen (amendment 1 before the run, which replaced gate 2: SEED's printed −1.33 bits for Higgs/R² n_s against Planck + ACT 2025 is not reproduced by the sealed Gaussian form, −1.19, nor by SEED's own uniform-N form, −1.26; the 0.07 to 0.14 bit difference is SEED's and is left open). Both gates pass (E1 best case 6.931 against 6.93; Higgs/R² n_s against Planck 2018 +4.05 against +4.03). Numbers [arithmetic] on [cited] inputs and on P5 and P7's [computed] values.

## 1. Parts (bits; charge log₂ 15 = 3.91 per camp)

| row, number | today | best case |
|---|---|---|
| E1 top pole mass (170.97 ± 0.48 against 172.60 ± 0.57) | +2.87 | +6.93 |
| E14 top m_t(m_t) (dm/dM = 0.95) | — | +7.54 (SEED: 7.56) |
| E15 Σm_ν, normal | 0 (bound only) | +3.58 |
| E10 Higgs/R² n_s | −1.19 | +4.85 |
| E12 n_s window [0.962, 0.966] | −1.48 | +5.09 |
| E12 axion mass, 50 to 200 μeV | 0 (not measured) | +2.32 |
| E8 δ_CP windows (218° ± 32° today) | **−8.10** | +2.02 |
| E8 Σm_ν, 60 to 84 meV | 0 (bound only) | +3.27 |

## 2. Camps

| camp | today (worst) | best case |
|---|---|---|
| H_D, empty desert (E1/E14, E15, E13) | −1.04 | +7.22 |
| H_D with E10 instead of E13 | −2.23 | **+12.07** |
| H_O, populated (E12, E8) | **−13.48** | +8.79 |

**Reading (the plan's rule):** in the best case the sealed rows favour H_D (by 3.3 bits), and H_D with Higgs inflation passes SEED's 10-bit bar, if every number lands. Today H_O stands far lower, almost entirely because E8's CP phase windows ([5°, 40°] ∪ [320°, 355°]) lie about 3σ from PDG 2026's 1.21π.

## 3. Caveats that the bits do not show

- **The best case of H_D with E10 needs n_s to come back to 0.9635**; today's 0.9743 ± 0.0034 sits 2.8σ above it. With E13 instead, H_D's best case is +7.2, below H_O's.
- **H_D's top-mass bits and P7's meter pull in opposite directions.** E1/E14 earn their best case only if a threshold scan finds the top pole mass near 171 GeV; P7 reads today's mass as 172.6, which is the tension D_obs ≈ +0.010 expresses. The scorecard does not resolve that tension; it prices it.
- E8 and SEED's δ_CP: the PDG 2026 value is a summary-table average with S = 1.2; a later global fit could move it.

## 4. What this does not show

Bits measure sharpness and luck, not truth. The ranges and future precisions are choices, sealed before the run.
