# P5 report: neutrinos and the empty desert

Plan frozen at `f30ac85840f7`; `run.py` committed before the run. The first run crashed before printing any number (a scalar where an array was needed); the fix was committed and the run repeated (commit history). Gates: both pass (seesaw bound 10^14.171 against 10^14 ± 0.48; mass arithmetic exact). Converged. Numbers [computed] unless tagged.

## 1. The light neutrinos with the lightest below 10⁻⁵ eV (PDG 2026 inputs, L3)

| ordering | masses (eV) | Σm_ν (eV), 68 % | m_ββ (meV), over the phases |
|---|---|---|---|
| normal | 0, 0.00872, 0.05021 | 0.0589 (0.0587 to 0.0592) | 1.5 to 3.7 |
| inverted | 0.04944, 0.05020, 0 | 0.0996 (0.0988 to 0.1004) | 18 to 49 |

(m_lightest = 10⁻⁵ eV instead of 0 changes nothing at these digits.)

Against today's limits ([cited, L1]; outcome, not part of the prediction): DESI DR2 + CMB, Σm_ν < 0.064 eV (95 %, ΛCDM): the normal line is 5 meV below it, the inverted line 36 meV above it. KamLAND-Zen, m_ββ < 28 to 122 meV: both lines are below.

## 2. The seesaw window of the meter

For m_ν = 0.0502 eV (the heaviest light neutrino above), heavy neutrinos move the meter by more than the budget (|D| > B, D negative) above **M_N = 10^13.79 GeV** for one and **10^13.48 GeV** for three degenerate ones. Below that the seesaw is invisible to the meter. Together with P3: a seesaw cannot fill D_obs; it can only make it larger.

## 3. Sealed

Row **E15** ([`sealed/E15.md`](../../sealed/E15.md)): the empty desert's light neutrinos, normal ordering Σm_ν = 0.0589 eV, m_ββ 1.5 to 3.7 meV. The premise (lightest below 10⁻⁵ eV) is [cited, L3]; the inputs are [cited, L3]; the numbers are [computed].

## 4. What this does not show

Whether the νMSM is right; leptogenesis; the X-ray line and the heavy neutral lepton searches (pointers only). The comparison with DESI and KamLAND-Zen rests on abstracts.
