# P12: Does the instrument reproduce GAMBIT's singlet once the conventions agree?

Registered under the owner's instruction to execute the whole map. It follows decision [0010](../../decisions/0010-gambit-convention-settled.md). State: [`STATUS.md`](../../STATUS.md).

## In plain words

Our calculator was checked against one published paper on the singlet particle (P2). A second published check, by the GAMBIT collaboration, failed in the first attempt by a factor of two. The factor turned out to be a difference in how the two groups write down the same quantity. This study repeats the comparison with that factor taken into account.

## Question

With λ_GAMBIT = 2λ, does `extended.run` reproduce GAMBIT's stabilised singlet point (λ_hS = 0.5, m_S = 1.3 TeV)?

## Instrument

`extended.run`, as validated in P2. Nothing in `src/` changes.

## Gates

See PLAN.md. Gates 7 and 8 are the gates of P2's attempt 1 with the convention fixed.

## What it will not decide

Anything about GAMBIT's two-loop running, beyond the stated tolerances.
