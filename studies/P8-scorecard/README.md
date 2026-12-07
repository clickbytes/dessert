# P8: In bits, which camp do the sealed rows favour if their numbers land?

Work package P8 of [`CHARTER.md`](../../CHARTER.md), section 6. State and gates: [`STATUS.md`](../../STATUS.md).

## In plain words

SEED sealed fourteen predictions. Some need an empty desert and some need it populated, so they cannot all be right. This study fixes in advance how the two camps will be scored when measurements arrive, counting every number of a chosen row, including those that already look bad.

## Why it matters

Without a rule fixed in advance, whichever camp lands a number will be declared the winner.

## Instrument

The bit rule of SEED iteration 155, applied to both camps.

## Gates

To be fixed in the plan. At least: the rule reproduces SEED's printed totals for E1 and E14 (9.22 and 9.85 bits, best case).

## Output

Two net-bit totals, best and worst case, for the empty-desert camp and for the populated-desert camp.

## What it will not decide

Bits measure how sharp and how lucky a prediction was. They do not measure whether the idea behind it is true.

## Sources

- SEED iteration 155 (see [`PROVENANCE.md`](../../PROVENANCE.md)).

## Next step

Wait for P4 to P7. Then write the scoring rule as a sealed file before any new measurement is read.
