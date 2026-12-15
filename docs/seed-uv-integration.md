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

## Update 2026-12-15: asymptotic-safety Higgs scan, reported by a SEED run (not reproduced here)

A SEED working run (imported as [research/modular-flavour](https://github.com/clickbytes/SEED/blob/9c0fdac/research/modular-flavour/README.md), PR clickbytes/SEED#199, pending review) scanned the asymptotic-safety condition λ = β_λ = 0 at a transition scale k_tr with the three-loop engine and the linearised matching of SEED's `R08F`. It does not change any sealed row or the meter of this repository. It is relevant to the shared assumption (the desert) in three ways:
- **Natural scale:** at k_tr = M_Pl the condition misses the measured pair (Mt, Mh) by 29 sigma, in line with SEED's F1/F2 reading.
- **Free scale:** with k_tr free (about 4e17 GeV) and alpha_s as a nuisance (0.1180 ± 0.0009, typed from memory in that run, to be sourced) the 1-dof chi2 is 7.3 for Mt = 173.34 ± 0.82, 8.8 for Mt = 172.57 ± 0.42, and 3.4 when a 0.7 GeV scheme systematic is added; without the alpha_s nuisance it is 11.95 for the second case. The verdict is a function of the top-mass input and of alpha_s, as the P13 text above asks (fixed-input against refitted sensitivity).
- **Reading:** a free k_tr moves both Mt* and Mh*, so "not excluded" is not a prediction; if this is brought into a study it belongs under the P13 extension with the transition scale declared as an explicit input and a recovered original script. The imported run used SEED's `R08F2_foundation_3loop.py`; no number from it is used in a gate here.
Pending: the `upstream/seed` submodule pointer is not moved (the change is on an unmerged SEED branch).

