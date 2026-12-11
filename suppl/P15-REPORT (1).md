# P15 report: which scalars can fill the meter, and what would betray each

Plan frozen at `4220d15ab4cf` and committed (b367461) before the run; CPU float64, 2000 steps. All four gates pass (reference point −0.0143614; KR-b −0.00296; this integrator against `dessert.extended` to 10⁻¹⁵ for the singlet and for a jump). Convergence: with 4000 steps no solution moved by more than the 0.06 % spacing of the check grid. Inputs: P7 row A (M_t 172.60). Numbers are [computed] from `output.txt` unless a source is named. **The result is partial** (FRAMEWORK section 4): the catalogue and the witness bounds rest on notes read at L2.

The Standard Model line at row A: λ(M_Pl) = −0.01047; λ = 0 at 4.04 × 10¹⁰ GeV (the instability scale); smallest λ = −0.01078 at 3.5 × 10¹⁷ GeV.

## 1. The catalogue (by citation)

The scalars with a renormalisable linear coupling to Standard Model fields are the 19 of 1711.10391, table 1 [cited, L2]. Three of them change the quartic at tree level (eq. D.6): the singlet 𝒮 (1,1)₀ and the triplets Ξ (1,3)₀ and Ξ₁ (1,3)₁. The second doublet φ and the quadruplets Θ₁, Θ₃ reach only |H|⁶ (eq. D.42). So:

- **class T** (sudden push): 𝒮, Ξ, Ξ₁;
- **class L** (gradual push): any scalar through its portal |H|²|X|², which includes the other 16 of the catalogue and stable multiplets.

## 2. Class T: the jump of tangency and the witnesses

| M (GeV) | 𝒮: jump | 𝒮: \|sin θ\| | Ξ: jump | Ξ: T | Ξ₁: jump | Ξ₁: T | Ξ₁: v_Δ (GeV) |
|---|---|---|---|---|---|---|---|
| 10³ | 0.00799 | 0.031 | 0.00695 | +0.108 | 0.00546 | −0.042 | 3.2 |
| 10⁴ | 0.00902 | 0.0033 | 0.00805 | +0.0013 | 0.00665 | −0.0005 | 0.35 |
| 10⁶ | 0.01048 | 3.6 × 10⁻⁵ | 0.00972 | 1.5 × 10⁻⁷ | 0.00860 | −6.7 × 10⁻⁸ | 4.0 × 10⁻³ |
| 10⁸ | 0.01130 | 3.7 × 10⁻⁷ | 0.01077 | 1.7 × 10⁻¹¹ | 0.00996 | −7.7 × 10⁻¹² | 4.3 × 10⁻⁵ |
| 10¹⁰ | 0.01166 | 3.8 × 10⁻⁹ | 0.01132 | 1.8 × 10⁻¹⁵ | 0.01080 | −8.4 × 10⁻¹⁶ | 4.5 × 10⁻⁷ |
| 3 × 10¹⁰ | 0.01169 | 1.3 × 10⁻⁹ | 0.01139 | 2.0 × 10⁻¹⁶ | 0.01093 | −9.4 × 10⁻¹⁷ | 1.5 × 10⁻⁷ |

Mass windows (lower end from the witness bound fixed in the plan; upper end the instability scale, 4.04 × 10¹⁰ GeV):

| resident | lower end, primary bound | lower end, weaker bound | killed? |
|---|---|---|---|
| 𝒮 | 191 GeV (\|sin θ\| < 0.216) | — | no |
| Ξ | 1.54 TeV (T < +0.047, conditional at S = 0) | 0.95 TeV (T < +0.12, marginal) | no |
| Ξ₁ | 1.45 TeV (T > −0.021, conditional) | 0.73 TeV (T > −0.08, marginal) | no |

Reading:

- **The jump is not one number.** An early jump is amplified by the running: the singlet needs 0.0080 at 1 TeV and 0.0117 at 3 × 10¹⁰ GeV. The additive step used in P14 (the depth of the minimum, here 0.0108) is 35 % too large at 1 TeV and 8 % too small at the top of the window.
- **Triplets need less than the singlet**, because their charge slows the fall of g₂ (g₂(M_Pl) = 0.516 to 0.527 against 0.505) and the gauge terms push λ up: at 1 TeV, 0.0070 for Ξ and 0.0055 for Ξ₁.
- **Each has a different witness, and all three fade with mass.** The singlet shows as a universal reduction of the Higgs couplings (|sin θ| = 0.031 at 1 TeV, falling as 1/M). The triplets show in the W mass with opposite signs: Ξ raises it (T > 0), Ξ₁ lowers it (T < 0), both as 1/M². Above about 10 TeV none of the three is visible to these witnesses.
- **Ξ₁ is the scalar of the type II seesaw.** If the triplet that fills the meter also gives the neutrinos their mass (m_ν = 0.05 eV), the scale of its Yukawa coupling y = m_ν/v_Δ runs from 2 × 10⁻¹¹ at the lower edge to 4.5 × 10⁻⁴ at the instability scale: **below 5 × 10⁻⁴ everywhere in the window**. A seesaw triplet with couplings of order one (v_Δ of order 0.05 eV, M near 10¹⁴ GeV) would sit above the instability scale and cannot fill the meter. The published 1080 GeV limit on doubly charged scalars (2211.07505, L1) assumes decays to charged leptons; with v_Δ of order GeV the decays go to W pairs (from memory, not read), so that limit is not applied here.
- **The size of what the main run neglects** (variant, an estimate: its gauge terms are derived, not sourced): with the portal and self-coupling of Ξ generated from zero by its gauge interaction, the jump falls from 0.00695 to 0.00575 at 1 TeV (17 %) and by 2 % at 10¹⁰ GeV. The lower edge of Ξ would move down by about a tenth.

## 3. Class L: the portal of tangency (gauge-neutral proxy, λ_X(M) = 0)

| M (GeV) | N = 1 | N = 2 | N = 4 | N = 12 | N λ_p² |
|---|---|---|---|---|---|
| 10³ | 0.263 | 0.192 | 0.139 | 0.083 | 0.07 to 0.08 |
| 10⁴ | 0.288 | 0.211 | 0.153 | 0.090 | 0.08 to 0.10 |
| 10⁶ | 0.342 | 0.249 | 0.180 | 0.106 | 0.12 to 0.14 |
| 10⁸ | 0.410 | 0.297 | 0.213 | 0.125 | 0.17 to 0.19 |
| 10¹⁰ | 0.546 | 0.390 | 0.278 | 0.162 | 0.30 to 0.32 |

No point is masked: the largest coupling met before M_Pl is 0.85. With λ_X(M) = 0.1 (the choice of P3) the N = 1 column reads 0.247, 0.273, 0.328, 0.400, 0.540.

Reading:

- **The meter fixes N λ_p² as a function of the mass**, almost whatever N is: about 0.08 at 1 TeV, 0.3 at 10¹⁰ GeV. The later the resident appears, the stronger its tie to the Higgs must be, by a factor two in λ_p over seven decades.
- **Nothing in this study kills class L.** It stays perturbative to the Planck scale at every mass and N tried. What is killed is one member only: the stable singlet that is all of dark matter (P4). A singlet that decays is class T; the other members (a second doublet, charged or coloured scalars) are not in the ledger and were not confronted with any search here.
- Tangency asks for more than the end-point condition of P3 (0.247 against its band of 0.20 to 0.23 at 1 TeV with λ_s = 0.1), because λ may not dip below zero on the way.

## 4. The Landau-pole filter (one loop, gauge coupling only)

| n-plet (complex scalar) | M = 10³ GeV | 10⁶ GeV | 10¹⁰ GeV |
|---|---|---|---|
| 3 | no pole | no pole | no pole |
| 5 | pole far above M_Pl | far above | far above |
| 7 | 10^16.6 GeV, **killed** | 10^21.1 | 10^27.2 |
| 9 | 10^8.0, **killed** | 10^11.5, **killed** | 10^16.3, **killed** |

A septuplet is excluded near the TeV scale only; a nonet everywhere below 10¹⁰ GeV. Quintuplets pass this filter. The quartic couplings of large multiplets can fail earlier and were not computed.

## 5. Rows proposed for a third version of the ledger

| fact | resident | mass | transfer | tag | who sees it |
|---|---|---|---|---|---|
| (fills the meter) | singlet with a linear coupling or a vacuum value, 𝒮 | 0.2 TeV to 4 × 10¹⁰ GeV | jump +0.0080 (1 TeV) to +0.0117 (3 × 10¹⁰ GeV) | [computed]; window [partial, L2] | Higgs couplings, \|sin θ\| ≈ 31 GeV/M near 1 TeV |
| (fills the meter) | triplet Ξ (1,3)₀ | 1.5 TeV to 4 × 10¹⁰ GeV | jump +0.0070 to +0.0114 | [computed]; window [partial, L2] | W mass up, T ≈ +0.11 (TeV/M)² near 1 TeV; g₂ running |
| neutrino masses | triplet Ξ₁ (1,3)₁, type II seesaw | 1.4 TeV to 4 × 10¹⁰ GeV | jump +0.0055 to +0.0109; needs y below 5 × 10⁻⁴ | [computed]; window [partial, L2] | W mass down, T ≈ −0.04 (TeV/M)² near 1 TeV; doubly charged scalar to W pairs; g₁, g₂ running |
| (fills the meter) | any other scalar, N real components, through its portal | up to at least 10¹⁰ GeV | gradual; N λ_p² = 0.08 (1 TeV) to 0.3 (10¹⁰ GeV) | [computed, proxy] | direct searches; for charged ones the gauge meter (P13) |

## 6. What this does not show

- One resident at a time; no combination (SMASH is a combination and stays as in P10).
- The triplets' portal quartics are zero in the main run; the variant shows the size of that choice for Ξ only.
- Class L is a proxy without the multiplet's own gauge terms and other portal invariants.
- The bounds on sin θ and T are single numbers from notes at L2; direct searches for the new scalars were not read. The conditional T interval is this study's arithmetic.
- P14 used SEED's iteration-134 input map at M_t = 172.57 (depth of the minimum 0.0109, instability scale 3.8 × 10¹⁰ GeV); this study uses the repository's instrument at row A (0.0108, 4.0 × 10¹⁰ GeV). The two are not to be mixed.
