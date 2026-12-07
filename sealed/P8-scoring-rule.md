# The scoring rule of the two camps (study P8, sealed 2026-12-07)

Sealed before any new measurement is read. It applies SEED's rule of iteration 155 (`upstream/seed/docs/iterations/iter-155.md`) to the camps of CHARTER.md section 5. This file is never edited; a change is a new file that names it.

## Rule

- For each predicted number: bits = log₂(R · L), with L the likelihood of the measurement under the prediction and R the range of a uniform null.
  - Gaussian prediction μ ± σ_p, measurement x ± σ_m: L = φ(x; μ, √(σ_p² + σ_m²)).
  - Prediction "uniform on a set W" (an interval or a union): L = (1/|W|) ∫_W φ(y; x, σ_m) dy.
  - A bound (upper or lower limit) or no measurement: 0 bits.
- Every number of a chosen row counts, also those in tension. Two rows that state one condition (E1 and E14) count once: the one whose measurement exists.
- Charge: −log₂ N, N = the number of sealed rows when scored (15 today: SEED's E1 to E14 and E15).
- Best case: each number lands on the centre of its prediction with the precision stated below; worst case: today's measurements. Both are reported for each camp and each allowed choice of rows.

## Camps and numbers

| camp | row | number | prediction | today's measurement | future precision (best case) | R |
|---|---|---|---|---|---|---|
| H_D | E1 / E14 | top mass | E1: pole 170.97 ± 0.48 GeV; E14: m_t(m_t) 161.44 ± 0.29 GeV | pole/MC 172.60 ± 0.57 GeV (P7 row A′: 0.27 ⊕ 0.5) | threshold scan 0.1 GeV (pole); for E14 0.1 GeV converted, ⊕ 0.023 GeV | 150 GeV (E1); 150 GeV × dm/dM for E14 (as SEED iteration 164) |
| H_D | E15 | Σm_ν, normal ordering | 0.0589 ± 0.0003 eV | upper limit only | 0.01 eV | 0.3 eV |
| H_D | E13 or E10 (choice) | E13: r unobservable; E10: n_s | E13: a bound (0 bits); E10/Higgs inflation: 0.9635 ± 0.0019 | n_s 0.9743 ± 0.0034 (Planck + ACT DR6 + DESI 2025, as read in SEED iteration 155) | n_s 0.002 | 0.2 |
| H_O | E12 | n_s | uniform on [0.962, 0.966] | 0.9743 ± 0.0034 | 0.002 | 0.2 |
| H_O | E12 | axion mass | uniform in log₁₀ on [50, 200] μeV | none | found inside | 3 decades (10⁻⁶ to 10⁻³ eV) |
| H_O | E8 | δ_CP | uniform on [5°, 40°] ∪ [320°, 355°] | 218° ± 32° (PDG 2026: 1.21 +0.19 −0.17 π, symmetrised) | 15° | 360° |
| H_O | E8 | Σm_ν | uniform on [0.060, 0.084] eV | upper limit only | 0.01 eV | 0.3 eV |

## What it does not do

Bits measure how sharp and how lucky a prediction was, not whether the idea is true. The ranges R and the future precisions are choices, fixed here.
