# P4 report: the thermal Higgs-portal singlet cannot fill the meter

Plan frozen at `5f363ab67f59`; `run.py` committed before the run. **The first run had a code error**: the bisection for λ_fill took a non-perturbative (NaN) point as "below the target", so λ_fill stuck at 1.5 and the overclosure test was wrong; its output is kept unedited in [`code-error-run/`](code-error-run/output.txt). The fix (a NaN counts as above) was committed before the second run; nothing in the plan changed. Second run: both gates pass (relic fit at 795 GeV: 0.2434 against 0.239 ± 0.024; λ(M_Pl) at the 1407.6015 zero point: −3.9 × 10⁻⁵), converged (λ_fill unchanged at 4000 steps). Numbers [computed] unless tagged; the LZ bound is [arithmetic] on a number read at L2.

## 1. Result

| m_S (GeV) | λ_fill (D = D_obs) | λ_rel (all of dark matter) | status | R = σ_eff / LZ bound |
|---|---|---|---|---|
| 70 | 0.201 | 0.019 | underabundant | 172 |
| 167 | 0.201 | 0.048 | underabundant | 79 |
| 397 | 0.209 | 0.118 | underabundant | 36 |
| 613 | 0.213 | 0.186 | underabundant | 24 |
| 947 and above | 0.217 to 0.23 | 0.29 to 1.1 | **overcloses** (λ_fill < λ_rel) | — |

- Smallest R over 70 GeV to 5 TeV: **22.4** at 659 GeV (D_obs central); 25.6 (D_obs − σ) and 19.6 (D_obs + σ). Above about 700 GeV the singlet that fills the meter has too weak a portal to annihilate and overcloses the universe.
- **Decision rule: negative.** No thermal Z2 singlet between 70 GeV and 5 TeV can be all or part of dark matter and fill the meter: it is excluded by direct detection by at least a factor of 20, or by the relic density. Because the LZ bound used grows linearly from its minimum, the real limit is stronger and the true factor is larger.
- The charter's hand estimate (a factor "near 20", CHARTER section 4) is confirmed.

(The line "at 795 GeV: R = 18.9" in `output.txt` is computed with a formula that does not apply the overclosure test; at 795 GeV the singlet overcloses, λ_fill 0.215 < λ_rel 0.243. It is not used.)

## 2. What it means

A boson that fills the meter must be something other than a thermal Higgs-portal relic: a scalar with a vacuum value (P3 G2: λ_hS ≈ 0.06, any mass), a heavier or non-thermal field, or a jump (P6, P10). P9 and P10 take this up.

## 3. What this does not show

Masses below 70 GeV or above 5 TeV; non-thermal production; λ_s ≠ 0.1 (it moves λ_fill only slightly at one loop); the real LZ curve (behind a site check that was not bypassed; a reading would only strengthen the exclusion).
