# P9: Can one resident do the work?

Work package P9, added by [decision 0004](../../decisions/0004-one-resident-hypothesis.md). State: [`STATUS.md`](../../STATUS.md).

## In plain words

Maybe there is not a crowd of unknown particles in the desert, but one. It may be a known particle whose properties are not measured yet (the Higgs field's self-interaction; whether the neutrino is its own antiparticle), or one new particle that does several jobs at once. One newcomer has few free settings, so if it must explain several facts it has to predict concrete numbers, which experiments can then check.

## Why it matters

The charter has two hypotheses: the desert is empty (H_D), or the Standard Model ends at an intermediate scale (H_O). This is a third, H_1: exactly one resident. If the top-mass meter of P7 reads a positive transfer, a boson must supply it. A stable thermal singlet that does so looks excluded by direct detection (charter section 4, to be checked in P4), so the boson would have to be something else, and one particle with several roles is the case that predicts the most.

## Candidates

1. **Known, poorly measured:** the Higgs self-coupling; the Majorana or Dirac nature and absolute mass of the neutrino.
2. **One new scalar that mixes with the Higgs:** it would supply the transfer (slow term and tree-level jump), could make the electroweak phase transition strong (a route to the matter surplus), and would show up as changed Higgs couplings, a resonance decaying to two Higgs bosons, and possibly gravitational waves.
3. **A change of rules rather than of content:** gravity as an asymptotically safe theory, which has been argued to imply λ(M_Pl) = 0 and β_λ(M_Pl) = 0 with an empty desert (to be read; the reference is now only a pointer).

## A pointer from outside the framework (2026-12-07)

A cloud session of 2026-12-07 ran exploratory scripts (`seed_lambda.py`, `s_relic.py`, `pq_window.py`; the handover package, outside this repository) on three single or paired residents: a real singlet with a heavy neutrino, the same singlet as all of dark matter, and a Peccei–Quinn field with a heavy neutrino. They were run **with no plan fixed beforehand and on an instrument that has passed no gate**, so by rules 2 and 3 nothing is read from them here. They are kept as a pointer for the count this study starts with:

- A resident with two free couplings (portal and neutrino Yukawa) can always be tuned to meet the two conditions λ(M_Pl) = 0 and β_λ(M_Pl) = 0. Two parameters against two conditions predict nothing; only a third condition (the relic density, the axion as dark matter, the matter surplus) makes such a candidate eligible.
- The Peccei–Quinn candidate is SMASH, row E12 of SEED (iteration 159), whose own reading there is that the coincidence of its scale with the instability scale "is an input". The scripts' bound on the radial-mode mass coincides, within their search step, with the Standard Model's instability scale, so it adds no condition.
- Any threshold chosen to cancel a measured miss is what [RULES.md](../../RULES.md) section 2 forbids. A candidate from this list enters P9 only if it is written into the plan with its conditions before the run.

## Instrument

The validated instrument of P2 and the map of P3. First a count: for each candidate, the number of free parameters against the number of conditions (λ(M_Pl) = 0, β_λ(M_Pl) = 0, a strong phase transition, the measured D). Only candidates with at least as many conditions as parameters go on, because only they predict.

## Gates

None of its own: it reads only from P2's validated instrument. Its predictions are sealed with `tools/dessert.py seal` before any data that test them, as [RULES.md](../../RULES.md) section 2 requires.

## What it will not decide

It cannot show that only one resident exists. It can show that one candidate is enough, or that none is, and say what the survivor predicts.

## Sources

To be read (P9.1 of the plan): a singlet with a strong electroweak phase transition; Shaposhnikov and Wetterich on asymptotic safety and the Higgs mass; ATLAS and CMS limits on Higgs-singlet mixing and on S to hh; the reach of LISA for a phase transition.
