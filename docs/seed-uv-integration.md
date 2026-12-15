# SEED UV integration — proposed controls, 2026-12-14

DESSERT remains responsible for thresholds and the high-energy desert. Its existing studies, gates, meter and sealed E15 are unchanged. The reported UV-04 H0 failure is scoped to a different effective gravity–matter ansatz; it neither invalidates DESSERT nor validates FOUNDATION.

Extend the existing P13 idea rather than opening a duplicate study:
- Reproduce one-loop inverse gauge-coupling flow and its independent invariant combinations; compare them with higher-order/threshold-corrected flow in a declared regime.
- Distinguish an RG trajectory from instantaneous beta-function zeros; audit initial/boundary conditions and continuity at thresholds.
- Test fixed-input and refitted sensitivities separately; report calibrated observables and independent residuals.
- Treat gravity correction coefficients, transition location/shape, matching conventions and allowed masses as explicit inputs. Do not hide them in a threshold transfer.
- Compare F1/F2 endpoint conditions, tangency and other boundary hypotheses only within their scopes. Keep the existing meter conditional on its original hypothesis.
- Require recovered original code, input provenance, independent numerical control and a frozen test before claiming a new study result.

References: [SEED scope](https://github.com/clickbytes/SEED/blob/8bc0befd4c154d0a95ac3eb1b4a6698c704d779c/docs/universal-research.md), [UV handoff (pending repository reproduction)](https://github.com/clickbytes/SEED/blob/8bc0befd4c154d0a95ac3eb1b4a6698c704d779c/docs/uv-session-handoff.md), [SEED-G interchange](https://github.com/clickbytes/SEED-G/blob/839d5200989f63ff12a2543880feef971fdf0a01/docs/CANDIDATE_INTERCHANGE.md). This note is a proposal, not a change to P13's state or a completed experiment. STATUS.md remains generated.

## Update 2026-12-15 (corrected the same day): FOUNDATION forms in the SEED import (reported, not reproduced here)

A SEED working run, imported as [research/modular-flavour](https://github.com/clickbytes/SEED/blob/master/research/modular-flavour/README.md) and written up in [docs/modular-flavour-phase3.md](https://github.com/clickbytes/SEED/blob/master/docs/modular-flavour-phase3.md), computed three forms of FOUNDATION (SEED `docs/foundation.md`) in the Standard Model alone, with its own three-loop engine (an independent second implementation) and inputs read from SEED `data/pdg-2024/values.md` (alpha_s 0.1180 ± 0.0009, M_t 172.57 ± 0.29 direct, 172.4 ± 0.7 pole from the cross-section) and M_h 125.20 ± 0.11 (`K22c_sourced_inputs.py`). No sealed row, gate, meter or study of this repository changes.
- **F1 at the end point:** critical top mass 170.973 GeV, against SEED's E1 170.97 ± 0.48 (independent agreement).
- **F1 and F2 at the end point M_Pl:** (M_t*, M_h*) = (174.21, 132.03) GeV, the same point as SEED `lambda-verdict.md` (M_h 131.97, 4.4 sigma there). The first version of this section said "29 sigma": that was the same point with the experimental M_h error only, and is withdrawn.
- **Tangency** (P14/P15's form; λ = β_λ = 0 at a scale the running chooses): μ* = 4.8 × 10¹⁷ GeV and M_t* = 170.95 GeV (lab value 170.776). It is one relation M_t(M_h, α_s), and its tension depends on how the measured top mass is read: chi2 for 1 dof is 30.6 (direct mass ± 0.29, α_s fixed), 12.6 (α_s free with its prior; pull +2.7 sigma), 7.9 and 5.8 (with an extra 0.5 GeV for the Monte Carlo against pole definition), 4.3 and 3.5 (pole mass 172.4 ± 0.7). This is the same dependence as P7's meter (3.5 standard errors, 2.4 with an extra half GeV). FOUNDATION stays an open, input-dependent path.
- The first version of this section quoted numbers that used inputs typed from memory; they are replaced by the sourced values above. No number from the import is used in a gate here.
Pending: the SEED-G dependency audit (lab knowledge flow, clickbytes `physics/SEED-SCOPE-2026-12-14.md`); the `upstream/seed` submodule pointer is not moved.
