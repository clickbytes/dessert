# P7: What does the top mass say about the desert, before and after a threshold scan?

Work package P7 of [`CHARTER.md`](../../CHARTER.md), section 6. State and gates: [`STATUS.md`](../../STATUS.md).

## In plain words

If the Higgs self-interaction really vanishes at the highest energy, then the top-quark mass tells us how much unseen physics there is in between. Today the reading is slightly positive, about two standard errors from zero. This study computes that reading with its full error budget and registers, before the measurement, what a future collider scan would show.

## Why it matters

It is the number the whole project is built around, and it must be registered before the measurement exists.

## Instrument

`dessert.critical` (the four-loop chain inherited from SEED iteration 164) and the instrument of P2.

## Gates

To be fixed in the plan. The inherited chain is already pinned by `tests/test_engine.py` to SEED's printed numbers.

## Output

D_obs with its budget for each definition of the top mass; the forecast for a threshold scan.

## What it will not decide

It reads the meter under the assumption lambda(M_Pl) = 0. It does not test that assumption.

## Sources

- [1307.3536](../../literature/1307.3536.md)
- [1502.01030](../../literature/1502.01030.md)

## Next step

Wait for P2 (only for the sum rule; the Standard Model part can be planned now from the inherited chain).
