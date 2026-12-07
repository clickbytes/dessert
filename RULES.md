# The rules of the test (sealed 2026-12-07)

This file is sealed: its hash is in [`sealed/SEALS.sha256`](sealed/SEALS.sha256) and the audit fails if it changes. New rules are added in a new file.

They exist to stop one thing: explaining a miss away after the fact.

## 1. The quantity

```
λ(M_Pl) = λ_SM(M_Pl) + D
```

- λ_SM(M_Pl) is the Higgs self-coupling of the Standard Model alone, run from the measured masses to the Planck mass (1.22 × 10¹⁹ GeV), with the instrument of this repository.
- D is the sum of the transfers of everything beyond the Standard Model.
- The budget is **B = 0.0019**, the width of prediction E14 ([`sealed/E14.md`](sealed/E14.md)) expressed in λ.
- "The desert is empty" means |D| < B.

## 2. No rescue

If a threshold scan of top-quark pairs misses E14, and no particle beyond the Standard Model has been found, the miss counts against "λ(M_Pl) = 0 and an empty desert" together.

An unseen threshold may not be invoked afterwards. Such a jump of λ is free, it does not decouple, and allowing it would make the condition impossible to refute.

## 3. The sum rule

If a new particle is found and its coupling to the Higgs field is measured, its transfer D_i is computed with the validated instrument of study P2, and the prediction is corrected by exactly that amount. The test then reads

```
λ_SM(M_Pl) + Σ D_i(found) = 0   within the budget.
```

No other correction is allowed.

## 4. One convention

V = λ|H|⁴ with m_h² = 2λv², v = 246 GeV. A real singlet S enters as ½ λ_hS S²|H|² + ¼ λ_S S⁴. Every formula taken from a paper is converted to this convention, and the conversion is shown ([`src/dessert/conventions.py`](src/dessert/conventions.py)).

## 5. Predictions are added, never changed

E1 and E14 stay as they were sealed in SEED. A sharper or corrected statement is a new sealed file that names the one it supersedes. The best case of any score counts only one of two statements of the same condition.
