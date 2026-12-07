# 0009: the Higgs quartic of GAMBIT's singlet model, as far as it could be read

Date: 2026-12-07. Written by the assistant while executing the owner's map (node A2). This decision records a finding; it changes no closed study.

## Finding

- GAMBIT's Z2 singlet paper 1806.11281, eq. 1 (L2 note, Sections 2 and 3.1 read verbatim), writes ½λ_h|H|⁴ and m̄_h = √(−2μ_H²). The tree-level relation is then m_h² = λ_h v², so λ_h(GAMBIT) = 2 λ(house).
- The SpecBit code read for decision 0006 sets `HiggsIN = -0.5*pow(mH,2)`, i.e. μ_H² = −m_h²/2. This agrees with the same relation.
- 1705.07931 (the paper of P2's former gates 6 to 8) prints no Higgs quartic. The model file of FlexibleSUSY was again not found (four paths gave 404).

The factor of about 2.05 between GAMBIT's singlet effect and ours in attempt 1 of P2 is therefore **consistent with a factor 2 of convention**. It is not proven: the convention is read in the sister paper, not in the paper of the gates, and not in the model file.

## What follows

Gates 6 to 8 stay out of P2, which is closed. They can return only in a new study or a new attempt with its own plan, comparing λ_GAMBIT/2 with ours. Whether to do that is the owner's choice.

## Addendum, 2026-12-07 (later the same day)

A further search of GAMBIT's own repository (`GambitBSM/gambit_2.0`, branch `release_2.0`) found only parameter headers. `ScalarSingletDM_Z2.hpp` has `DEFINEPARS(mS, lambda_hS)`, `ScalarSingletDM_Z2_running.hpp` has `DEFINEPARS(mS, lambda_hS, lambda_S)`, and `StandardModel_Higgs.hpp` has `DEFINEPARS(mH)`. No SARAH or FlexibleSUSY model file is browsable there, so the convention still cannot be read at L3 from the spectrum generator. The finding above stands as stated: a consistent reading at L2, not a proof.
