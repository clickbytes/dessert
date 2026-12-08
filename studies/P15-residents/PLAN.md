# P15 plan: which scalars can fill the meter, and what would betray each?

Written 2026-12-08, before any run of this study. The owner's question: narrow the candidates for the unknown resident of the desert to those that are not illogical, and say how each could be caught. It follows P14 (only a positive scalar threshold below the instability scale closes the gap) and two limits of the ledger: P3 and P9 counted one kind of resident (singlets), and P4 killed only the stable singlet that is all of dark matter.

## 1. Instrument and inputs

- `dessert.sm.beta` (three loops) plus one-loop resident terms written in this study's `run.py`: a generalisation of `dessert.extended` to N real components, to the one-loop gauge coefficients of a charged multiplet, and to a jump. RK4 in t = ln μ², 2000 steps with a grid point at the threshold. Convergence: 4000 steps must change every printed jump or coupling by less than 1 %; otherwise the point is not read.
- Inputs: P7 row A (M_t 172.60, M_h 125.20, α_s 0.1180, M_W 80.3692) through `matching.start`; μ from M_t to `engine.MPL`.
- Statistic: **tangency** (P14). The smallest jump, or portal coupling, for which the minimum of λ(μ) over [M_t, M_Pl] is not negative.
- Constants fixed here: v = 246.22 GeV, α(M_Z) = 1/127.95, m_h = 125.20 GeV, m_ν = 0.05 eV, perturbativity bound 4π (the mask of P3).

## 2. Gates

Each passes when |value − target| ≤ tolerance.

| # | gate | source | target | tolerance |
|---|---|---|---|---|
| 1 | λ(M_Pl) at the reference point of 1307.3536 through this integrator, residents off | 1307.3536 | −0.0143 | 0.0001 |
| 2 | KR-b point through this integrator with N = 1 (M_S 620 GeV, λ_hS 0.185, λ_s 1/6): λ(1.2 × 10¹⁹ GeV) | 1407.6015 | −0.0029 | 0.0005 |
| 3 | this integrator minus `dessert.extended` (validated in P2) at the Z₂ singlet point M_S = 1 TeV, λ_hS = 0.2, λ_s = 0.1: λ(M_Pl) | SEED: definition | 0 | 10⁻⁶ |
| 4 | the same difference for a jump of 0.01 at 10⁸ GeV | SEED: definition | 0 | 10⁻⁶ |

If a gate fails, nothing below is read.

## 3. Part A: the catalogue (by citation, no run)

The scalars that have a renormalisable linear coupling to Standard Model fields are the 19 of 1711.10391, table 1. A tree-level term in the quartic (their C_φ4, eq. D.6) comes from three of them: the singlet 𝒮 (1,1)₀ and the triplets Ξ (1,3)₀ and Ξ₁ (1,3)₁, with

δλ = κ²/(2M²) for 𝒮 and Ξ, δλ = 2|κ|²/M² for Ξ₁,

and λ above the threshold larger than below (eq. D.8). The second doublet φ and the quadruplets Θ₁, Θ₃ reach only |H|⁶ at tree level (eq. D.42). So there are two classes: **class T** (𝒮, Ξ, Ξ₁: a sudden push) and **class L** (any scalar with a portal |H|²|X|²: a gradual push through loops). The note `literature/1711.10391.md` is at L2, so every statement that rests on it is marked partial.

## 4. Part B: class T, the sudden push

Masses M = 10³, 10⁴, 10⁶, 10⁸, 10¹⁰ and 3 × 10¹⁰ GeV. Above M: the jump δλ, and the one-loop gauge coefficients of the multiplet, Δb₂ = 1/3 for Ξ; Δb₂ = 2/3 and Δb₁ = 3/5 (SU(5) normalisation) for Ξ₁; none for 𝒮. Portal quartics are zero in the main run. Reported: the δλ(M) of tangency, g₂ at M_Pl, and the witnesses, in closed form from δλ:

- 𝒮: |sin θ| = [2 δλ v²/(M² − m_h²)]^½ (the formula of P14);
- Ξ: T = +2 δλ v²/(α M²), from C_φD = −2κ²/M⁴ (eq. D.44) and αT = −v² C_φD/2;
- Ξ₁: T = −δλ v²/(α M²), from C_φD = +4|κ|²/M⁴; the triplet's vacuum value v_Δ = (δλ/2)^½ v²/M; the neutrino Yukawa scale y = m_ν/v_Δ.

Variant for Ξ: the portal (λ_p/2)|H|²Ξ² and the self-coupling (λ_Ξ/4)(Ξ²)² start at zero at M and run at one loop (per d ln μ, in units of 1/16π²; N = 3):

β_λ ⊃ (3/2)λ_p², β_λp = λ_p[12λ + 10λ_Ξ + 4λ_p + 6y_t² − (33/2)g₂² − (3/2)g′²] + 6g₂⁴, β_λΞ = 2λ_p² + 22λ_Ξ² − 24g₂²λ_Ξ + 12g₂⁴.

The g⁴ and g² terms were derived for this plan from the one-loop effective potential (the same derivation gives the Standard Model's (3/8)[2g₂⁴ + (g₂² + g′²)²] and the N = 1 limit equals `extended`); they are not taken from a source and are checked by no gate. The variant is therefore reported as an estimate of the size of the neglected term, not as a result.

**Kill.** A candidate of class T is killed if no mass below the instability scale meets its witness bound. Bounds, fixed here:

- 𝒮: |sin θ| < 0.216 (2307.01615, as in P14).
- Ξ, Ξ₁: T inside the 2σ interval at S = 0 and U = 0 of the fit of 2607.09861 (S = 0.01 ± 0.07, T = 0.02 ± 0.05, correlation +0.94), that is T ∈ [−0.021, +0.047] (my arithmetic: mean 0.02 − 0.94 × (0.05/0.07) × 0.01, width 0.05 × (1 − 0.94²)^½). Reported beside it: the marginal 2σ interval [−0.08, +0.12]. The conditional interval is the primary one because these triplets shift T and not S at tree level.

The lower end of each mass window is where the bound is met; the upper end is the instability scale. Both notes behind the bounds are at L2 or below: the windows are partial.

## 5. Part C: class L, the gradual push

A gauge-neutral proxy: N real scalars X_i with V ⊃ (λ_p/2)|H|² X² + (λ_X/4)(X²)², no vacuum value, switched on at M. One loop, same units:

β_λ ⊃ (N/2)λ_p², β_λp = λ_p[12λ + 2(N + 2)λ_X + 4λ_p + 6y_t² − (9/2)g₂² − (3/2)g′²], β_λX = 2λ_p² + 2(N + 8)λ_X².

N = 1, 2, 4, 12 (a real singlet, a complex singlet, a doublet's four components, a coloured doublet's twelve); M = 10³, 10⁴, 10⁶, 10⁸, 10¹⁰ GeV; λ_X(M) = 0 (variant: 0.1 for N = 1, the choice of P3). Reported: the smallest λ_p(M) of tangency, and λ_p, λ_X at M_Pl.

**Kill at a mass:** a coupling above 4π before M_Pl at the tangency point, or no solution below λ_p = 4. The proxy leaves out the multiplet's own gauge terms and its other portal invariants; it is exact only for gauge singlets, and the report says so. The stable Z₂ singlet that is all of dark matter stays killed (P4) and is not rerun.

## 6. Part D: the Landau-pole filter (closed form)

A complex scalar SU(2) n-plet at M adds Δb₂ = n(n² − 1)/36. At one loop g₂ has a pole at μ_L = M exp[2π/(b₂′ α₂(M))] when b₂′ = −19/6 + Δb₂ is positive. n = 3, 5, 7, 9; M = 10³, 10⁶, 10¹⁰ GeV; α₂(M) from the Standard Model run. **Kill:** μ_L < M_Pl. This is the gauge coupling only; the quartic couplings of large multiplets can fail earlier and are not computed here.

## 7. Outputs

`run.py`, `output.txt`, `results.json`, `REPORT.md` with: the gates; the table of class T (jump, witnesses, mass windows); the table of class L (portal by N and M, with the masked points); the Landau table; and the rows proposed for a third version of the ledger. Every number in the report comes from `output.txt` or from a source named beside it.
