# Search design (phase 1)

The design is the frozen plan of study P21 ([`studies/P16-witness-matrix/PLAN.md`](../studies/P16-witness-matrix/PLAN.md)): the closed list of hypotheses with their priors, the meters, today's data, the actions with their costs. This page summarises it and, after P21's run, carries the order of work that follows from it.

## The closed list

| class | members | why in | what is out, and why |
|---|---|---|---|
| H0 | nothing missing | the null | — |
| H2 | the Monte Carlo top mass is biased | P14 S1 left up to 0.5 GeV | a read-out that closes 1.8 GeV is not supported by any source read |
| H3 | gravity with ξ ~ 10⁸ | P14 S3.1: the only gravitational way | gravity at the Planck end (P14: 170.78 to 170.95 GeV for any onset) |
| H1 | 𝒮, Ξ, Ξ₁ (class T), any portal scalar (class L), SMASH | P15, P10 | fermions (wrong sign, P3, P5); scalars above the instability scale (tangency, P14); the stable dark-matter singlet (P4); septuplets near 1 TeV and nonets below 10¹⁰ GeV (Landau pole, P15) |

## What P21 found (2026-12-08)

- On today's data every hypothesis that supplies D earns the same ≈ 2.6 bits against H0; the suppliers cannot be told apart (P21, section 1).
- With a log-uniform mass, a class T resident most likely sits near 10⁷ GeV, where the Higgs couplings and the W mass do not see it (EIG ≤ 0.03 bits).
- Only the top mass (≈ 0.4 to 0.6 bits) and SMASH's two signals (r 0.39, axion 0.27 bits) carry information.

## Order of work

| # | item | why here | state |
|---|---|---|---|
| 1 | read the cross-section pole mass (2603.28865) | the affordable step with the most bits (0.38, hours) | done: P22, z = 3.96, the gap does not depend on the Monte Carlo mass |
| 2 | space A: is there any condition beyond λ = 0? | P21 §4: the next work must create meters; a second condition would be a meter of its own | done: P23, coverage 1.0, 475 hits all uninformative (best −4.6 bits after trials); three terms not run |
| 3 | P13: a target for the gauge meter | the only computed witness for H1-L, triplets and coloured scalars | done: P13, asymptotic safety gives 182.25 GeV (15σ above the measurement); charged residents move it 0.3 to 4.3 GeV, none closes the gap |
| 4 | gravitational-wave witnesses (a Peccei–Quinn transition near 10¹⁰ GeV, axion strings) | the only possible witness for H1 above 10 TeV other than SMASH's | closed by citation (K5.11): axion strings at f_A ~ 10¹¹ GeV are about 10⁻¹² too weak (detectable from η ≳ 10¹⁴ GeV); the PQ transition itself has no gravitational-wave statement in the sources read |
| 5 | α_s: the joint m_t–α_s posterior | P22: α_s now moves the meter more than the top mass | waits for a publication |
| — | external, years: r to ± 0.001, haloscopes 50 to 200 µeV, further cross-section pole masses | 0.27 to 0.39 bits each | outside the programme |
| — | external, decades: a threshold scan (with α_s) | the largest single step, 0.57 bits | outside the programme |

End conditions are unchanged (brief, section 1): (a) ≥ 10 bits from two independent meters and a sealed prediction; (b) the closed list exhausted and the deciding measurements listed.

## State at 2026-12-09: end condition (b) reached

Every item the programme can do alone is done (1 to 4); item 5 waits for a publication. No meter reached 10 bits and nothing was sealed, so end condition (a) is not met. End condition (b) is: the closed list (H0 to H3) is exhausted on today's data, and the measurements that would decide it are listed above (a threshold scan with α_s, 0.57 bits; further cross-section pole masses; r to ± 0.001; haloscopes at 50 to 200 µeV; the sign of T for Ξ against Ξ₁, K5.10). What the programme established:

- the gap is real and does not depend on the Monte Carlo mass (P22, z 3.96), and α_s would have to be about 0.1226 to close it (K5.9);
- no second condition can be read from short formulas near M_Pl (P23, coverage 1.0);
- the only second meter with a mechanism, asymptotic safety, misses the top by 9.6 GeV and sees residents only at the GeV level (P13);
- the residents cannot be told apart on today's data (P21); the sign of T can separate the two triplets (K5.10); gravitational waves cannot witness a Peccei–Quinn resident at 10¹¹ GeV (K5.11).
