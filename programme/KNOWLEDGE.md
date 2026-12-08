# What the programme knows (phase 0)

Written 2026-12-08 from the files named in each row, read on that date. Every row was checked against its file unless the status says "not checked". The brief's section 4 was compared with the files; differences are listed at the end. Levels: **L1 to L4** are reading levels of a paper (FRAMEWORK section 4); **file** means a computed number read from a results file of a study whose gates passed; **SEED** means a row of the SEED repository (sibling checkout `../SEED`, commit `b0446f5`, or the pinned submodule `upstream/seed`).

Status: **established** (computed with gates passed, or read at L3 or better), **partial** (rests on a note read at L1 or L2), **killed** (a hypothesis excluded by a stated criterion), **open**, **not checked** (the source is not in reach).

## K0. The instruments, run once (2026-12-08)

| check | result |
|---|---|
| `python tools/dessert.py check` | clean |
| `python -m pytest -q` (this repository) | 27 passed |
| SEED `python -m pytest -q` (submodule `upstream/seed`) | 114 passed, 3 skipped |
| P15 `run.py` again | every number of `results.json` reproduced to a relative 3 × 10⁻¹⁴ (only the code commit differs) |
| inverse-ceremony scripts | not run (not in reach) |

## K1. The condition and the gap

| id | claim | number | source | level | status |
|---|---|---|---|---|---|
| K1.1 | λ_SM(M_Pl) at the reference point of 1307.3536 | −0.014361 | `studies/P7-meter/results.json`, gate 1 | file | established |
| K1.2 | the meter at P7 row A (M_t 172.60 ± 0.27 as pole) | D = +0.01047 ± 0.00302, z = 3.47, 5.5 B | `studies/P7-meter/results.json` | file | established (inputs at L2: partial) |
| K1.3 | the same with 0.5 GeV for the top-mass interpretation (A′) | σ_D 0.00440, z = 2.38 | same | file | established |
| K1.4 | the meter from the MS-bar mass of the cross section (B) | D = +0.0083 ± 0.0124, z = 0.67 | same | file | established |
| K1.5 | four-loop y_t lowers D by 0.0012 | +0.00931 (row A) | same | file | established |
| K1.6 | forecast: σ_M_t 0.1 GeV gives σ_D 0.0026 (4.1σ); with α_s to 0.0001, 0.0010 (10.1σ) | | same | file | established |
| K1.7 | critical top pole mass, end point at 1.22 × 10¹⁹ GeV | 170.972 GeV (E1: 170.97 ± 0.48) | `studies/P6-inflation-planck/REPORT.md`; `sealed/E1.md` | file, SEED | established |
| K1.8 | moving the end to the reduced Planck mass shifts it by | −0.026 GeV (0.09 B) | P6 report | file | established |
| K1.9 | m_t(m_t) at the condition | 161.44 ± 0.29 GeV (E14, sealed) | SEED `docs/predictions.md` row E14 | SEED | established (a prediction) |
| K1.10 | tangency top mass (min λ = 0), SEED map at 172.57 | 170.78 GeV; end point 170.81 | `studies/P14-decoders/REPORT.md` | file (run state) | established; instrument of SEED iteration 134, not to be mixed with K1.2 |
| K1.11 | instability scale at row A | 4.04 × 10¹⁰ GeV; min λ −0.01078 at 3.5 × 10¹⁷ GeV | `studies/P15-residents/REPORT.md` | file | established |
| K1.12 | the measured point is near-critical beyond chance | p = 0.00120 (uniform prior), 0.00025 (log-uniform) | SEED `experiments/2026-12-07-iter134/output-crit134.txt` lines 5 and 6 | SEED | established (SEED's run) |
| K1.13 | asymptotic safety asks for M_h 128.5 ± 1.6 GeV at today's top mass | | SEED `docs/leads.md` row 43 (iteration 150) | SEED; source read from abstracts | partial |
| K1.14 | M_h needed at the measured top for the condition | 128.67 (end point), 128.69 GeV (tangency) | P14 report, S3.2 | file | established; the same residual in M_h units, not a second witness |

## K2. Read-out of the top mass (hypothesis H2)

| id | claim | number | source | level | status |
|---|---|---|---|---|---|
| K2.1 | direct (Monte Carlo) mass, PDG 2026 listing | 172.60 ± 0.27 GeV | `literature/pdg-2026-top-alphas.md` | L3 | established as a number; its reading as a pole mass is the open question of H2 (P7 calls rows A, B partial) |
| K2.2 | pole from cross sections; MS-bar from cross sections (PDG 2024) | 172.4 ± 0.7; 162.5 +2.1 −1.5 GeV | P14 report S1 | cited in P14 | partial |
| K2.3 | pole-mass ambiguity | ≈ 0.11 GeV renormalon + ≈ 0.3 GeV higher orders | 1605.03609 via P14 S1 | not noted in `literature/` | partial |
| K2.4 | the read-out can explain at most ≈ 0.5 GeV of the 1.8 GeV | | P14 S1 | file + cited | partial |
| K2.5 | pole mass from differential tt̄ cross sections, no direct mass as input (Ball, ter Hoeve, Stegeman; not the NNPDF collaboration) | 172.81 ± 0.26 GeV (NNLO: 172.31 ± 0.25; settings span 171.95 to 172.81) | `literature/2603.28865.md` | L3 | established as a number; on the meter D = +0.0118 ± 0.0030, z 3.96 (P17) |
| K2.6 | with the α_s of the same fit (0.1204) the meter reads z 2.2 | | P17 | file | established; α_s is now the lever |

## K3. Decoders (P14)

| id | claim | number | source | status |
|---|---|---|---|---|
| K3.1 | gravity at the Planck end cannot close the gap: λ(k_tr) = 0 gives 170.78 to 170.95 GeV for any onset 10¹⁵ to 10¹⁹ GeV | | P14 S3.1 | killed as cause |
| K3.2 | the measured top with gravity alone needs ξ ≈ 3 × 10⁸ (6 × 10⁷ reduced) | | P14 S3.1 | open (H3) |
| K3.3 | one-loop effective potential shifts the tangency mass by +0.05 GeV | | P14 S4.1 | killed as cause |
| K3.4 | tangency sharpens the meter against random deserts by × 1.6 only | 8.8 % → 5.6 % | P14 S2.1.2 | established |
| K3.5 | the KSVZ quark of SMASH at 10¹⁰ GeV moves the tangency mass by +0.04 GeV; trace g₃(M_Pl) 0.4977 vs 0.4872 | | P14 S2.3.1 | established; witness needs P13 |

## K4. Residents (P1 to P5, P9 to P11, P15)

| id | claim | number | source | status |
|---|---|---|---|---|
| K4.1 | bosons push λ up, fermions down | | P3 report | established |
| K4.2 | heavy neutrinos only move D negative; \|D\| > B above 10^13.79 (one) and 10^13.48 GeV (three) | | P5 report | established; seesaw cannot fill D |
| K4.3 | Z₂ singlet near 1 TeV fills D with λ_hS ≈ 0.20–0.23 (λ_s 0.1) | | P3 G1 | established |
| K4.4 | singlet with a vacuum value fills D with λ_hS ≈ 0.053–0.073 at any mass | | P3 G2 | established |
| K4.5 | the stable singlet that is all of dark matter and fills D | excluded by ≥ 19 (direct detection) or overcloses above ~700 GeV | P4, P9 | killed |
| K4.6 | class T catalogue: 𝒮 (1,1)₀, Ξ (1,3)₀, Ξ₁ (1,3)₁; 16 others class L | | 1711.10391 via P15; table 1 and table 7 re-read verbatim 2026-12-08 (operator level confirms the classes) | partial (L2: the coefficients of D.6, D.44 not re-read) |
| K4.7 | tangency jumps at 1 TeV: 0.00799 / 0.00695 / 0.00546; at 3 × 10¹⁰ GeV: 0.01169 / 0.01139 / 0.01093 | | P15 output | established (computed) |
| K4.8 | windows: 𝒮 from 191 GeV; Ξ from 1.54 TeV (0.95 weak); Ξ₁ from 1.45 TeV (0.73 weak); all to 4.04 × 10¹⁰ GeV | | P15 report | partial (bounds L2) |
| K4.9 | witnesses: \|sin θ\| 0.031 at 1 TeV (𝒮); T +0.108 (Ξ), −0.042 (Ξ₁) at 1 TeV, falling as 1/M² | | P15 report | established (computed from the jump) |
| K4.10 | Ξ₁ as the type II seesaw needs y < 5 × 10⁻⁴ | | P15 report | established |
| K4.11 | class L: N λ_p² ≈ 0.07–0.08 at 1 TeV to 0.30–0.32 at 10¹⁰ GeV, perturbative everywhere | | P15 report | established (proxy) |
| K4.12 | Landau pole: septuplet killed near 1 TeV, nonet below 10¹⁰ GeV; quintuplet passes | | P15 report | established (one loop) |
| K4.13 | SMASH: F1 fixes δ(m_ρ) at 0.0112–0.0116; F2 cannot be met | | P10 report | established |
| K4.14 | scalaron: no jump; gradual push above 3 × 10¹³ GeV | | P11 report | established (L2 source) |
| K4.15 | Higgs-inflation jumps move D by 4 to 15 B, sign not fixed | | P6 report | partial |

## K5. Scores and other meters

| id | claim | number | source | status |
|---|---|---|---|---|
| K5.1 | sealed rows in bits: empty camp best case +7.22 (+12.07 with E10); populated camp today −13.48 (δ_CP) | | P8 report | established (arithmetic on sealed rule) |
| K5.2 | empty desert neutrinos: Σm_ν 0.0589 eV (normal), m_ββ 1.5 to 3.7 meV | E15 | `sealed/E15.md` | established (sealed) |
| K5.3 | the gauge couplings miss a common point by 77σ | | SEED `README.md` | established (SEED) |
| K5.4 | 22 observables in 32 numbers have rank 14; 18 directions felt by none | | SEED `docs/seed-function.md` line 37 | established (SEED) |
| K5.5 | SMASH axion 50 to 200 µeV; r ≳ 0.004 | E12 | SEED `docs/predictions.md` row E12 | partial (abstract-level, soft window) |
| K5.6 | P12: GAMBIT's singlet effect to 1.5 %; scale of the minimum 2.6 × off (gate failed) | | P12 report | established (with failed gate) |
| K5.7 | P13: under asymptotic safety (1803.04027, critical trajectory) the gauge couplings at M_Pl fix M_t = 182.25 ± 0.56 GeV, 15σ above the measurement; charged residents shift it by 0.3 to 4.3 GeV, the singlet by 0 | the meter exists but its model misses by more than any resident moves it | P13 | open (needs a computed gravitational sector) |
| K5.11 | gravitational waves from the axion-string network: Ω_GW ∝ η⁴, detectable for η ≳ 10¹⁴ GeV (1910.04781, 1912.02569); SMASH's f_A of 3 × 10¹⁰ to 1.2 × 10¹¹ GeV (1610.01639) lies three orders below, about 10⁻¹² in amplitude (arithmetic from the η⁴ scaling); detectable only with a non-standard early era (1912.02569, ref. 25, not read) | no gravitational-wave witness for H1 above 10 TeV in standard cosmology | 1910.04781, 1912.02569 | closed by citation |
| K5.10 | the two triplets enter C_ϕD with opposite signs: −2κ_Ξ²/M⁴ (real Ξ) and +4κ_Ξ₁*κ_Ξ₁/M⁴ (complex Ξ₁) (1711.10391, appendix D.4.1, TeX source) | the sign of T is a witness that separates Ξ from Ξ₁, which P16 lumped together | 1711.10391 | open (a T-sign witness for a future EIG run) |
| K5.9 | α_s as the lever of the gap: P17 row C gives D = 0.01183 at α_s 0.1180 and 0.00560 at 0.1204; linear extrapolation puts D = 0 at α_s ≈ 0.1226 (arithmetic, not run), 5σ above the PDG 2025 average 0.1180 ± 0.0009 (`pdg-2026-top-alphas`, eq. 9.25) and 6σ above FLAG 2024's 0.1183 ± 0.0007 (eq. 9.23) | α_s cannot close the gap within today's averages; NNPDF's own 0.1204 halves it | P17, pdg-2026-top-alphas | closed by arithmetic |
| K5.8 | two-term relations among the five couplings near M_Pl, top mass hidden: 822 distinct invariant predictions cover 160 to 185 GeV completely; 475 hits at 172.60, none informative | coverage 1.0; best −4.6 bits after trials | P18 | killed (as evidence for a second condition) |

## K6. Rows of the brief not in reach

| id | brief section | claim | status |
|---|---|---|---|
| K6.1 | 4.5 | inverse ceremony: Jacobian singular values 38.2 … 0.32; bridge battery (only Gatto–Sartori–Tonin survives); flavour scan 630 relations, 2 hits, 0.66 expected | not checked (`inverse-ceremony/` not in reach) |
| K6.2 | 4.6 | tension and bits per top-mass read-out (6.3 bits from NNPDF) | not checked (`H0-czy-mamy-wszystko` not in reach); P17 recomputes: 9.3 bits for row C with P7's error budget, 4.6 with the settings spread; P16 with E1's full budget gives ≈ 2.6 bits |
| K6.3 | 4.3, 4.4 | THEORY-OF-OBJECTIVITY and HRCM readings | not used (outside this repository; decision 0016) |

## Differences between the brief (section 4) and the files

1. **SEED F1 + F2 "M_t 174.3, M_h 132.0 GeV (iteration 134)"** (brief §2) is not found in SEED `docs/foundation.md` by a search for either number. Not used until located.
2. **P14's tangency figures** (170.78 GeV, depth 0.0109) are on SEED's iteration-134 map at 172.57 GeV; the brief states them beside P15's (row A, 0.0108) correctly, and both are kept apart here (K1.10, K1.11).
3. **Window of Ξ**: the brief rounds 1.54 TeV to 1.5 TeV and Ξ₁'s 1.45 TeV to 1.4 TeV; the files are used.
4. **The positive control of `../big-unknown/PLAN.md`** (λ = 0 must be a 2σ hit at the measured point across the window) cannot pass with today's inputs: the measured point sits 3.5σ from λ(M_Pl) = 0 (K1.2). This is a flaw of that plan, not a finding about λ; study P18 states space A with the top mass hidden instead.
5. **"NNPDF 2026, 172.80 ± 0.26, abstract only"** (brief §2, §4.6): the paper (read in full, L3) is by three authors using the public NNPDF framework, and its value is 172.81 ± 0.26 GeV.
6. Nothing else in section 4 contradicts a file read here.

## Residuals, each in a form that does not depend on a choice of description

| residual | value | invariant form | meters that see it |
|---|---|---|---|
| R1 the top-mass gap | D = +0.0105 ± 0.0030 (row A) | λ_SM at the tangency, or the critical top mass minus the measured one (both independent of the end scale, P6, P14) | top mass by every road; threshold scan |
| R2 non-unification | 77σ (SEED) | Δ₁₂₃ = −40.6 ± 0.5 (brief, not checked) | gauge running, P13 |
| R3 δ_CP against E8 | −8.1 bits | a phase, scheme-free | neutrino oscillation |
| R4 n_s against E10/E12 | 0.9743 ± 0.0034 vs 0.9635 | a ratio of powers | CMB |
| R5 the Higgs mass for the condition at the measured top | 128.7 vs 125.20 GeV | the same as R1 (K1.14) | not independent |
