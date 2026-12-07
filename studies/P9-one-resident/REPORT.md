# P9 report: can one resident do the work?

Plan frozen at `6364c4396dca`; `run.py` committed before the run, together with one fix made before the run (a non-finite point counts as above zero in the F1 bisection). Both gates pass (λ(M_Pl) at the 1407.6015 zero point −3.9 × 10⁻⁵ against 0 ± 0.0005; relic line at 795 GeV 0.2434 against 0.239 ± 0.024). Converged (7 × 10⁻¹⁴). Numbers [computed].

## 1. The Z2 point: two conditions, two parameters

The singlet that is all of dark matter **and** fills the meter sits at:

| D_obs | m* (GeV) | λ_hS* | σ_SI (cm²) | R against the conservative LZ bound |
|---|---|---|---|---|
| −σ | 611 | 0.185 | 8.1 × 10⁻⁴⁶ | 24.0 |
| central | **702** | **0.214** | 8.2 × 10⁻⁴⁶ | **21.1** |
| +σ | 776 | 0.238 | 8.2 × 10⁻⁴⁶ | 19.3 |

**Decision rule A: negative.** The only candidate whose count gives a point is excluded by direct detection by at least a factor of 19 (P4 found the same from the other side: 19.6 to 25.6).

## 2. The singlet with a vacuum value and F2

With λ_s = 0.1 and λ_hS set by F1 (0.055 at 1 TeV rising to 0.067 at 10¹⁶ GeV), β_λ(M_Pl) is **+6.96 × 10⁻⁵ at every mass** from 10³ to 10¹⁶ GeV (spread 2 × 10⁻⁷). The Standard Model value is +16.7 × 10⁻⁵, and its spread over the input errors is σ_β = 0.96 × 10⁻⁵.

**Decision rule B, as written: the resident moves β_λ(M_Pl) by more than σ_β** (by about 10 σ_β), so the plan's branch "F2 is not a condition" does not apply. Reading this needs care. The plan did not fix the following points in advance; they are added here.
- The shift comes almost entirely from F1 itself: λ(M_Pl) changes from −0.0105 to 0, and β_λ depends on λ. Any resident that meets F1 shifts β the same way. The shift does not depend on the singlet's mass.
- F2 asks for β_λ(M_Pl) = 0. Every point gives +6.96 × 10⁻⁵, which is 7 σ_β away from zero, and no mass changes it. **So F1 and F2 cannot both be met by this resident at λ_s = 0.1, and F2 does not single out a mass.** The singlet with a vacuum value still predicts no number.

## 3. Verdict

Among the residents counted in the plan, none predicts a number that survives today's data:
- the Z2 point is excluded (A);
- the singlet with a vacuum value meets F1 but not F2, at any mass (B);
- SMASH is P10.

## 4. What this does not show

- Other values of λ_s.
- A strong phase transition.
- Residents not in the table.
- That F2 should be demanded at all.
