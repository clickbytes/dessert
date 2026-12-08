# P16 plan: the witness matrix, and which next step separates the hypotheses most

Written 2026-12-08, before any run of this study. Phase 1 of the programme BIG UNKNOWN (decision 0016). The brief (section 7) asks for the matrix of what each hypothesis predicts for each meter, and for the expected information of every possible next calculation or measurement, so that the order of work follows bits and not taste.

## 1. Hypotheses and priors (closed list)

Classes with equal prior (decision 0016): H0, H1, H2, H3, each 1/4. H1 is split equally over five members (1/20 each).

| id | hypothesis | parameters (prior) |
|---|---|---|
| H0 | Standard Model to M_Pl plus FOUNDATION; today's gap is a fluctuation and the 0.5 GeV interpretation of the Monte Carlo mass | c, b ~ N(0, 0.5 GeV) |
| H2 | as H0, but the Monte Carlo mass carries a bias | c, b ~ U[0, 3] GeV |
| H3 | gravity with ξ ~ 10⁸ supplies D; no other witness computed | c, D ~ U[0, 0.03], b ~ N(0, 0.5) |
| H1-S | singlet 𝒮 (class T) supplies D | c, D, b, log₁₀ M ~ U[3, log₁₀ 4.04 × 10¹⁰] |
| H1-X | triplet Ξ (1,3)₀ (class T) | the same |
| H1-X1 | triplet Ξ₁ (1,3)₁ (class T) | the same |
| H1-L | any other scalar through its portal (class L) | c, D, b, log₁₀ M as above |
| H1-SM | SMASH: a scalar threshold below the instability scale with an axion | c, D, b; r ~ U[0.004, 0.01] |

- c is the critical top pole mass: c = 170.97 + 0.36 z_α + 0.317 z_o GeV, z standard normal (E1, `sealed/E1.md`: 170.97 ± 0.48 with 0.36 from α_s; 0.317 is the rest of the budget in quadrature).
- The true pole mass is c under H0 and H2, and c + D / 0.006489 under the others (P7 gate 2: dλ(M_Pl)/dM_t = −0.006489 per GeV). D ~ U[0, 0.03] (brief, section 7).
- The mass prior of the class T members starts at 1 TeV because the jump table of P15 does; the witness bounds of P15 are not used as priors but as data (section 3), so that they are not counted twice.

## 2. Meters (what each hypothesis predicts)

| meter | observable | prediction |
|---|---|---|
| mc | Monte Carlo top mass | pole + b |
| pole | a pole mass from cross sections or a global fit | pole |
| thr | a threshold-scan mass, expressed as a pole mass | pole |
| as | a new α_s, expressed as its part of c | 0.36 z_α |
| sin | \|sin θ\| of Higgs mixing | 𝒮: [2 δλ v² / (M² − m_h²)]^½; others 0 |
| T | the oblique parameter T | Ξ: +2 δλ v² / (α M²); Ξ₁: −δλ v² / (α M²); others 0 |
| r | the tensor-to-scalar ratio | SMASH: r; others 0 |
| axion | a haloscope signal in 50 to 200 µeV (yes/no) | SMASH: yes with probability 0.8; others: yes with probability 0.001 |

- δλ = J(M) · D / 0.01047: the tangency jump of P15 (`studies/P15-residents/results.json`, `class_T`, interpolated linearly in log₁₀ M between its six masses) scaled by the D it must supply. This scaling is an approximation chosen here (the jump is close to proportional to D at fixed M; it is not computed again).
- v = 246.22 GeV, α = 1/127.95, m_h = 125.20 GeV (P15, section 1).
- The 0.8 for the axion is a choice (SEED row E12 calls the window soft: a later string estimate gives 26 µeV); the 0.001 is a false-alarm rate. Both are scenarios, not sources.
- H3, H1-L: no witness beyond the top mass in this list. The gauge meter (P13) has no target and is not modelled.

## 3. Today's data (the posterior from which the next step is chosen)

| datum | value | source |
|---|---|---|
| mc | 172.60 ± 0.27 GeV | `literature/pdg-2026-top-alphas.md` (L3) |
| pole | 172.4 ± 0.7 GeV | PDG 2024 via P14 S1 (partial) |
| sin | 0 ± 0.108 (the bound \|sin θ\| < 0.216 read as 2σ) | 2307.01615 (L2, partial) |
| T | 0.02 ± 0.05 | 2607.09861 (L2, partial) |

The NNPDF 2026 pole mass (172.80 ± 0.26, abstract only) is **not** today's data: reading it is action A below. Correlations between the data are ignored (a stated simplification).

## 4. Statistic

For each action a (a set of meters with future errors): the expected information gain in bits about the hypothesis label,

EIG(a) = Σ_k P(k | today) ∫ P(y | k, today) log₂ [ P(k | y, today) / P(k | today) ] dy,

computed by Monte Carlo: 40,000 parameter draws per hypothesis weighted by today's likelihood; 20,000 outer draws of (k, θ, y). Also reported: today's posterior per hypothesis and in bits against H0; the expected posterior of the true hypothesis after each action.

## 5. Actions

| id | action | meters and future errors | cost (fixed here) |
|---|---|---|---|
| A | read the NNPDF 2026 fit in full (P17) | pole ± 0.26 | hours |
| B | a threshold scan at an e⁺e⁻ collider | thr ± 0.05 | decades |
| B2 | B with α_s to 0.0001 | thr ± 0.05, as ± 0.04 | decades |
| C1 | T to ± 0.02 (a future electroweak fit) | T ± 0.02 | years |
| C2 | T to ± 0.002 (a Z-pole collider) | T ± 0.002 | decades |
| D1 | \|sin θ\| to ± 0.05 (HL-LHC Higgs couplings) | sin ± 0.05 | years |
| D2 | \|sin θ\| to ± 0.02 (a Higgs factory) | sin ± 0.02 | decades |
| E | haloscopes cover 50 to 200 µeV | axion | years |
| F | r to ± 0.001 (LiteBIRD class) | r ± 0.001 | years |
| G | a further pole mass from cross sections, ± 0.4 | pole ± 0.4 | years |

## 6. Gates

| # | gate | source | target | tolerance |
|---|---|---|---|---|
| 1 | EIG of an oracle that reveals the label equals the entropy of today's posterior (difference, bits) | SEED: definition | 0 | 0.02 |
| 2 | EIG of an action with error 10⁶ | SEED: definition | 0 | 0.02 |

Convergence: a second run of every EIG with another seed must agree within 0.03 bits; otherwise the action is reported as not converged.

## 7. What each outcome will mean

- The order of phase 2 is set by EIG, cheapest first among actions within 0.1 bit of each other; actions that cost decades are reported but cannot be done by the programme.
- If no action costing hours or years gives more than 0.1 bit, the programme's own work cannot move the question, and phase 2 turns to calculations that create new meters (P13, space A) rather than to reading.
- Today's posterior in bits is reported; no hypothesis is claimed above 10 bits (decision 0016).

## 8. What this will not show

Whether a hypothesis is true. The numbers depend on the priors and scenarios fixed above; changing them is a new plan.
