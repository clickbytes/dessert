# P2: Does the engine reproduce the printed transfers?

Work package P2 of [`CHARTER.md`](../../CHARTER.md), section 6. State and gates: [`STATUS.md`](../../STATUS.md).

## In plain words

Before we compute anything new, the calculator must reproduce three numbers that other groups have already published: two for an extra scalar particle and one for heavy neutrinos. If it does not, nothing is read from it. The calculator for the Standard Model alone is inherited from SEED and already tested; the extension is not written yet.

## Why it matters

Studies P3 to P7 all use this instrument. It is the only place where a transcription error in a formula can be caught against someone else's number.

## Instrument

`dessert.engine` extended by a real scalar singlet (couplings lam_hS, lam_S), right-handed neutrinos (y_nu) and a jump of lambda, each switched on at its mass. Conversions through [`conventions.py`](../../src/dessert/conventions.py).

## Gates

Nine, listed in `study.toml`, with targets and tolerances fixed in the frozen [PLAN.md](PLAN.md): five from Khan and Rakshit (tables 1 and 2), three from GAMBIT 2017 §4.4 (one of them a calibration of the top mass), and the seesaw bound of Elias-Miró et al. 2011, read as a vacuum-lifetime bound ([decision 0003](../../decisions/0003-seesaw-gate-is-a-lifetime-bound.md)).

## Output

A validated instrument, with its regression tests.

## What it will not decide

Passing the gates shows that the formulas are transcribed and normalised correctly at the tested points. It does not show that the published numbers are right, and it tests one or two points per resident.

## Sources

- [1407.6015](../../literature/1407.6015.md)
- [1705.07931](../../literature/1705.07931.md)
- [1112.3022](../../literature/1112.3022.md)
- [0910.3167](../../literature/0910.3167.md)
- [1203.0156](../../literature/1203.0156.md)
- [1203.0237](../../literature/1203.0237.md)
- [1412.3811](../../literature/1412.3811.md)
- [1307.3536](../../literature/1307.3536.md)

## Next step

Attempt 1 failed four gates ([attempt-1/REPORT.md](attempt-1/REPORT.md)). Decision [0005](../../decisions/0005-second-attempt-of-p2.md) allows attempt 2: a dated amendment of PLAN.md, frozen, then a new run of `run.py`.
