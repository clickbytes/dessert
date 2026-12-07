# 0006: the three GAMBIT gates leave P2

Date: 2026-12-07. Owner's leave: decision [0005](0005-second-attempt-of-p2.md) (approved 2026-12-07), whose fallback this applies.

## Choice

Gates 6, 7 and 8 of P2 (GAMBIT-0, GAMBIT-lambda, GAMBIT-mu) are removed from attempt 2. They are not replaced by weaker tests under the same names. P2 has six gates: KR-0 to KR-d and the seesaw gate. A comparison with the published GAMBIT numbers is not part of the validation until the convention below is read.

## Why

Decision 0005 required the convention of the Higgs quartic in 1705.07931 to be read at L3 from the source of the spectrum generator. On 2026-12-07 three readings of public sources were tried:
- GAMBIT `SpecBit/include/gambit/SpecBit/ScalarSingletDM_Z2Spec.hpp`: parameter getters only (`lambda_h` is `get_LamH`);
- GAMBIT `SpecBit/src/SpecBit_ScalarSingletDM.cpp`: `v = 1/sqrt(sqrt(2) G_F)` (246 GeV), `input.HiggsIN = -0.5*pow(mH,2)`, `input.muSInput = pow(mS,2)-0.5*lambda_hs*pow(vev,2)`; nothing sets `lambda_h` from `m_h`;
- the FlexibleSUSY `model_files` listing had no directory for the model, and the model file was not found.

The singlet side agrees with the house convention (`mS^2 = mu_S^2 + lambda_hS v^2 / 2`), but the Higgs quartic, which decides whether gates 7 and 8 compare like with like, is not printed in anything read. The attempt-1 gap (GAMBIT's singlet effect about 2.05 times ours) stays a hypothesis, not a finding.

## What this does not do

It does not claim the gates would fail or pass. The singlet terms stay tested by gates 2 to 5 against 1407.6015, whose convention was read. It leaves a reading of FlexibleSUSY's generated source (or of the SARAH model file) as open work; if that is done, the three gates may return by a new decision and a new amendment, before any run.
