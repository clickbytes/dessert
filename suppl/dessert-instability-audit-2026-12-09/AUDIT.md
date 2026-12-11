# What in dessert rests on the instability scale Λ_I (audit, 2026-12-09)

Written for the lab run of 2026-12-09 (node I2 of the question tree), as a note the owner may add to dessert as `notes/instability-scale-audit.md`. **No study was rerun.** Every number below is quoted from the file named beside it; every "would move to" is a **reasoned estimate, not a computation**, and is labelled as such.

Base: `main` at `531ad8e`, plus the owner's P14 and P15 patches (`dessert-P14-P15`, six commits applied on a scratch branch to read line numbers). The delivered BIG-UNKNOWN patches (P16 to P18) and the README note of 2026-12-09 are listed in section 5 for completeness.

## 1. Why this audit

dessert's instability scale at P7's row A is Λ_I = 4.04 × 10¹⁰ GeV (`studies/P10-pq-seesaw/output.txt:1`, `studies/P15-residents/output.txt:7`). Claim 11 of AVED found that the same engine, at SMASH's inputs, gives 1.48 × 10¹¹ GeV where SMASH prints 6.5 × 10¹² GeV: a gap of log₁₀(6.5e12 / 1.48e11) = **1.64 decades**. Whether that gap is a difference of definition is being checked elsewhere (node I1). This note lists what in dessert would move, for two sizes of shift: **+1 decade** (Λ_I → 4.0 × 10¹¹ GeV) and **+1.6 decades** (Λ_I → 1.6 × 10¹² GeV).

Form of FOUNDATION and sense of "empty": Λ_I itself is a property of the Standard Model trajectory and depends on no form. P10 uses F1 at the end point (λ(M_Pl) = 0); P14 and P15 use tangency (min λ = 0). "Empty" is meant in the sense of the meter throughout.

## 2. How Λ_I is defined in dessert

Every computation uses the same definition: **the first renormalisation scale μ at which the MS-bar quartic λ(μ), run at three loops from the matching of `matching.start`, turns negative.** It is not the scale where the effective potential turns negative, and no field-dependent scale is involved.

- Code, `src/dessert/engine.py:61-62` (docstring of `run`): "mu_cross (first scale where lambda turns negative, NaN if never)". Implemented at `src/dessert/engine.py:52-54`: the first RK4 step with `lprev >= 0` and `x[4] < 0`, linearly interpolated in t = 2 ln μ.
- `studies/P10-pq-seesaw/PLAN.md:12`: "Λ_I: the first scale where λ_SM < 0 (`engine.run`, `mu_cross`), at row A and over 20,000 draws of P7's input errors (seed 13)".
- `studies/P14-decoders/PLAN.md:17` (P14 patch): "the SM instability scale (λ_SM = 0)". Computed at `studies/P14-decoders/run.py:72` by a root of the λ profile in log₁₀ μ, on SEED's iteration-134 input map at M_t = 172.57 (3.82 × 10¹⁰ GeV).
- `studies/P15-residents/run.py:156-158` (P15 patch): `ic = int(np.argmax(lam_sm < 0))`, then `MU_INST` by linear interpolation of λ_SM in log₁₀ μ; printed as "lambda = 0 at 4.044e+10 GeV (the instability scale)" (`studies/P15-residents/output.txt:7`).
- Literature, the paper's own words: `literature/1608.05414.md:23` "becomes negative at h = Λ_I ∼ 10^11 GeV"; `literature/1610.01639.md:28` "the matching scale mρ must be smaller than the SM instability scale ΛI".
- `literature/1610.01639.md:37`: "the window 'm_ρ < 4.4 × 10^10 GeV' of the summary text is therefore Λ_I at today's inputs (P10: 4.0 × 10^10 GeV at row A), not a statement of the paper."

Two values coexist and are not to be mixed (P15 report, `studies/P15-residents/REPORT.md:85`): 3.8 × 10¹⁰ GeV (P14, SEED's map at M_t 172.57) and 4.04 × 10¹⁰ GeV (P10, P15, the repository's instrument at row A, M_t 172.60). SEED's iteration 159 gives 4.49 × 10¹⁰ GeV at M_t 172.57 (`studies/P10-pq-seesaw/PLAN.md:21`).

## 3. Two ways Λ_I could be "higher", and why they must be kept apart

- **(D) A difference of definition or of inputs on SMASH's side.** dessert's λ trajectory is unchanged. Every number below that is computed *inside* dessert stays as it is; what changes is only the label when dessert compares its Λ_I with SMASH's printed one. The physical reason the P10 window ends at Λ_I (above it λ is already negative before the jump, `studies/P10-pq-seesaw/REPORT.md:12`) is internal and stands.
- **(E) An error of the engine.** Then the whole Standard Model trajectory is wrong, not only Λ_I, and the meter itself moves. A rough proxy (estimate): treat the error as an offset of the top mass. P14's table (`studies/P14-decoders/output.txt:6-8`) maps Λ_I to M_t: 10^10.6 ↔ 172.54, 10¹¹ ↔ 172.29, 10¹² ↔ 171.76, 10¹³ ↔ 171.39 GeV. Interpolated: +1 decade ↔ ΔM_t ≈ −0.6 GeV; +1.6 decades ↔ ΔM_t ≈ −0.9 GeV. With P3's slope of λ(M_Pl), −0.006476 per GeV (`studies/P3-map/output.txt:1`), λ_SM(M_Pl) = −0.0105 would become about **−0.0067** (+1 decade) or **−0.0048** (+1.6 decades): the meter shrinks by about 36 % or 54 %.

One observation against (E), from files already in the repository: the engine reproduces Buttazzo et al.'s λ(M_Pl) = −0.0143 at their reference point to 2 × 10⁻⁵ (`tests/test_engine.py:48-51`; gate 1 of P10, `studies/P10-pq-seesaw/output.txt:13`: −0.0143614 against −0.0143 ± 0.0001). An engine error large enough to move Λ_I by 1.6 decades would move λ(M_Pl) by about 0.006 (estimate above), some 60 times that tolerance. This favours (D) but does not prove it: SMASH's inputs differ from Buttazzo's, and the check is of λ at one point.

## 4. The list (main and the P14/P15 patches)

Column (D) is what moves if the gap is a definition; column (E) is the estimate if it is an engine error. "+1" and "+1.6" are the two shifts.

### 4.1 Computed numbers and gates

| # | File:line | Statement | (D) | (E), +1 decade | (E), +1.6 decades |
|---|---|---|---|---|---|
| 1 | `studies/P10-pq-seesaw/REPORT.md:11`; `output.txt:1`; `results.json:26` | Λ_I = 4.0 × 10¹⁰ GeV at row A (4.044e10) | unchanged; label it "λ_MS-bar = 0 at μ" | 4.0 × 10¹¹ GeV | 1.6 × 10¹² GeV |
| 2 | `studies/P10-pq-seesaw/REPORT.md:11` | over 20,000 draws, log₁₀ Λ_I = 10.61 (16 to 84 %: 10.02 to 11.36); 0.01 % stable to M_Pl | unchanged. Note: AVED's 1.48e11 (log 11.17) lies inside this band; SMASH's 6.5e12 (log 12.81) is far above its 84 % point | band ≈ 11.0 to 12.4 (estimate: a shift of the whole band); stable fraction rises, size not estimated | band ≈ 11.6 to 13.0; stable fraction rises further |
| 3 | `studies/P10-pq-seesaw/study.toml:23`; `PLAN.md:21`; `output.txt:14`; `STATUS.md:99` (generated) | gate 2: log₁₀ Λ_I at M_t 172.57 = 10.652 against SEED iteration 159, 10.652 ± 0.05: passed | unchanged. Note: this gate checks agreement with SEED, which shares the engine's lineage; it cannot detect an error common to both | would fail (11.65 against 10.652 ± 0.05) | would fail (12.25) |
| 4 | `tests/test_engine.py:52` | `assert 1e9 < out["mu_cross"][0] < 1e11` at Buttazzo's point | unchanged | would fail if the shift applies at Buttazzo's point too (estimate) | would fail |
| 5 | `studies/P10-pq-seesaw/REPORT.md:12`; `output.txt:3-10`; `run.py:56` (`mr = np.logspace(8, math.log10(LI), 25)`) | F1 window of SMASH: m_ρ from 10⁸ GeV up to Λ_I, δ = 0.0112 (10⁸) to 0.0116 (Λ_I) | unchanged inside dessert: the window top is where dessert's λ turns negative. Against SMASH's printed condition m_ρ < Λ_I, the comparison holds only if both Λ_I are the same quantity; if SMASH's is a different quantity, the statement "the window ends at SMASH's Λ_I" must say "at dessert's λ = 0 scale" | window m_ρ from 10⁸ up to ≈ 4 × 10¹¹ GeV; δ shrinks with the meter, ≈ 0.007 across the window (estimate: δ scaled by the meter) | window up to ≈ 1.6 × 10¹² GeV; δ ≈ 0.005 |
| 6 | `studies/P10-pq-seesaw/REPORT.md:13-17` | F2: β_λ(M_Pl) = +7.0 × 10⁻⁵ at every F1 point, 7 σ_β above zero; F1 + F2 have no solution; v_σ and the axion mass stay free | unchanged | the shift of β comes from λ(M_Pl) going to 0, not from m_ρ (REPORT:13); the conclusion "no m_ρ fixes F2" does not use the window top and should survive; the size +7.0 × 10⁻⁵ would move with the trajectory (not estimated) | same |
| 7 | `studies/P14-decoders/output.txt:2`; `REPORT.md:13` (P14 patch) | "Measured λ crosses zero at 3.8 × 10¹⁰ GeV" (SEED's iteration-134 map, M_t 172.57) | unchanged | 3.8 × 10¹¹ GeV | 1.5 × 10¹² GeV |
| 8 | `studies/P14-decoders/REPORT.md:20`; `output.txt:22-31`; `run.py:105-114` | S2.1: a step must come below 3.8 × 10¹⁰ GeV with h = 0.0109; "largest admissible step scale = instability scale 3.82e+10 GeV (plus the B tolerance)"; scalaron (above 3 × 10¹³) and heavy right-handed neutrinos killed; thresholds below 4 × 10¹⁰ alive | unchanged | step below ≈ 4 × 10¹¹ GeV; h ≈ 0.007 (estimate: the depth of the minimum shrinks with the meter); scalaron kill **stands** (3 × 10¹³ is 1.9 decades above); neutrino kill stands (it is by sign) | step below ≈ 1.5 × 10¹² GeV; h ≈ 0.005; scalaron kill still stands (1.3 decades above) |
| 9 | `studies/P14-decoders/REPORT.md:24`; `output.txt:19`; `run.py:94` (`k_meas = mu_cross`) | S3.1: the measured top needs k_tr = 3.8 × 10¹⁰ GeV, ξ ≈ M_Pl/k_tr ≈ 3 × 10⁸ (6 × 10⁷ reduced); gravitons killed as the cause | unchanged | k_tr ≈ 3.8 × 10¹¹, ξ ≈ 3 × 10⁷ (6 × 10⁶ reduced). By construction k_tr = Λ_I, so ξ ∝ 1/Λ_I. The kill (needs k_tr < 10¹⁵) stands | k_tr ≈ 1.5 × 10¹², ξ ≈ 8 × 10⁶ (1.6 × 10⁶ reduced); kill stands; still far above Higgs inflation's 10⁴ |
| 10 | `studies/P14-decoders/REPORT.md:33`, `:35`; `README.md:5` (P14 patch) | the dichotomy: a positive scalar threshold below 4 × 10¹⁰ GeV, or ξ ~ 10⁸; of the 1.8 GeV gap, ≈ 0.5 read-out, ≈ 0.05 potential, the rest a threshold below 4 × 10¹⁰ | unchanged | threshold below ≈ 4 × 10¹¹, or ξ ~ 3 × 10⁷; the gap itself shrinks to ≈ 1.2 GeV (estimate, the ΔM_t proxy), still not closed by read-out plus potential | threshold below ≈ 1.6 × 10¹², or ξ ~ 10⁷; gap ≈ 0.9 GeV, of which read-out plus potential could cover ≈ 0.55: the "cannot close alone" verdict becomes marginal |
| 11 | `studies/P14-decoders/REPORT.md:39` | open item S5.2: reheating against 3.8 × 10¹⁰ GeV | the comparison scale is unchanged | against ≈ 4 × 10¹¹ | against ≈ 1.5 × 10¹² |
| 12 | `studies/P15-residents/REPORT.md:5`; `output.txt:7`; `run.py:158` | "λ = 0 at 4.04 × 10¹⁰ GeV (the instability scale)" | unchanged | 4.0 × 10¹¹ | 1.6 × 10¹² |
| 13 | `studies/P15-residents/PLAN.md:47`, `:52`; `REPORT.md:25`; `output.txt:39`; `run.py:216` (`hi = math.log10(MU_INST)`) | class T kill rule and windows: "upper end the instability scale"; a candidate is killed if no mass below Λ_I meets its witness bound; none killed | unchanged | windows extend by a decade; the lower ends (191 GeV, 1.54 TeV, 1.45 TeV) do not depend on Λ_I; no kill can appear from a higher top (estimate: the kill only becomes harder) | same, +1.6 decades |
| 14 | `studies/P15-residents/REPORT.md:74-76` | windows: 𝒮 0.2 TeV to 4 × 10¹⁰; Ξ 1.5 TeV to 4 × 10¹⁰; Ξ₁ 1.4 TeV to 4 × 10¹⁰ GeV; jumps 𝒮 +0.0080 to +0.0117, Ξ +0.0070 to +0.0114, Ξ₁ +0.0055 to +0.0109 | unchanged | upper ends ≈ 4 × 10¹¹ GeV; every jump shrinks by ≈ 36 % (estimate, scaled by the meter); note that `dlam_at` (`run.py:208-211`) is flat beyond the last planned mass, 3 × 10¹⁰, so the code would report the top jump unchanged; the masses of the plan (`run.py:22`, up to 3 × 10¹⁰) would no longer reach the top | upper ends ≈ 1.6 × 10¹²; jumps ≈ −54 % |
| 15 | `studies/P15-residents/REPORT.md:38`, `:76`; `output.txt:43`; `run.py:238-240` | Ξ₁ as the type II seesaw scalar: y = m_ν/v_Δ from 2 × 10⁻¹¹ (lower edge) to 4.5 × 10⁻⁴ at the instability scale: "needs y below 5 × 10⁻⁴" | unchanged | y_hi ∝ M/√δλ: ≈ 4.5 × 10⁻³ at fixed δλ, ≈ 6 × 10⁻³ if δλ shrinks with the meter; the bound becomes "below ≈ 5 × 10⁻³" | ≈ 1.8 × 10⁻² (fixed δλ) to ≈ 2.6 × 10⁻² |
| 16 | `studies/P15-residents/REPORT.md:85` | P14 (3.8 × 10¹⁰) and P15 (4.0 × 10¹⁰) are not to be mixed | stands | stands | stands |

### 4.2 Statements in prose (no computation of their own)

| # | File:line | Statement | What would need rewording |
|---|---|---|---|
| 17 | `README.md:35` (main) | SMASH fills the meter "at any m_ρ from 10⁸ GeV up to the Standard Model's instability scale, 4.0 × 10¹⁰ GeV" | (D): add "where λ_MS-bar turns negative"; (E): "up to ≈ 4 × 10¹¹" or "≈ 1.6 × 10¹² GeV" |
| 18 | `OWNER.md:83` (main, generated from `studies/P10-pq-seesaw/study.toml:6`) | "the push can be placed anywhere below about 4 x 10^10 GeV" | edit `study.toml` and rebuild; same as row 17 |
| 19 | `studies/P1-ledger/REPORT.md:12` | "F1 fixes δ(m_ρ) at 0.0112 to 0.0116 below Λ_I" | (D) none; (E) δ ≈ 0.007 or ≈ 0.005 (row 5) |
| 20 | `CHARTER.md:38-43` | H_O: five scales near 10¹⁰ to 10¹¹ GeV, the first "the instability scale, 4.5 × 10¹⁰ GeV (iteration 159)"; the last "the singlet that cures the instability, which must be 'smaller than the instability scale'" | (D) none. (E) +1 decade: 4.5 × 10¹¹, still inside the PQ window (10⁹ to 10¹²) and next to the supersymmetry scale (≈ 3 × 10¹¹); +1.6 decades: 1.8 × 10¹², outside the PQ window's top and 0.8 decade above the supersymmetry scale: the coincidence argument of H_O weakens |
| 21 | `decisions/0007-study-p10-pq-seesaw.md:11`, `:15` | the summary-text window m_ρ < 4.4 × 10¹⁰ GeV; "The upper bound on m_ρ may coincide with the Standard Model's instability scale, in which case it adds no condition" | stands under both: the bound is Λ_I whatever its value, so it adds no condition either way |
| 22 | `studies/P9-one-resident/README.md:24` | the scripts' bound on m_ρ "coincides ... with the Standard Model's instability scale, so it adds no condition" | stands under both |
| 23 | `literature/1610.01639.md:37`, `:41` | the 4.4 × 10¹⁰ window is "Λ_I at today's inputs (P10: 4.0 × 10^10 GeV at row A), not a statement of the paper" | (D): add that the paper's own Λ_I (1608.05414: ∼10¹¹; AVED's comparison: 6.5 × 10¹² at SMASH's inputs) may be a different quantity; (E): the value moves as row 1 |
| 24 | `studies/P14-decoders/PLAN.md:17`; `studies/P15-residents/PLAN.md:3`, `:47`, `:52`; `studies/P15-residents/README.md:9` | kill rules and plan text stated against "the instability scale" without a number | frozen plans: never edited; they follow Λ_I by reference and need nothing |

### 4.3 Checked and found not to rest on Λ_I

- P3 maps (`studies/P3-map/PLAN.md:16`, `:18`): G2 and G4 run M from 10³ to 10¹⁸ GeV with no cut at Λ_I; G4's band "+0.009 to +0.014 from 10⁸ to 10¹⁵ GeV" (`REPORT.md:12`) has no Λ_I in it. Only through the meter (scenario E).
- P9 (`studies/P9-one-resident/output.txt:4-11`): the singlet with a vacuum value is solved from 10³ to 10¹⁶ GeV; no Λ_I cut.
- P12 (`studies/P12-gambit-check/run.py:41`, `:63`): uses `mu_min`, the scale of the minimum of λ, not `mu_cross`.
- P8 and `sealed/` (`sealed/P8-scoring-rule.md:22-23`): E12 is scored on n_s and the axion mass window (50 to 200 µeV), from SMASH's paper; Λ_I does not enter the bits.
- `CHARTER.md:86`: E13 "uses Standard Model running up to about 3 × 10¹⁰ GeV" is the inflation scale of that row, not Λ_I.
- Under (E), everything that uses λ_SM(M_Pl) moves (P7's meter, P5, P6, the sealed rows E1, E14, E15): that is the meter, not Λ_I, and is outside this audit.

## 5. Delivered patches beyond P15 (for completeness)

- `dessert-big-unknown-P16-P18/0001-…patch:143` K1.11 "instability scale at row A 4.04 × 10¹⁰ GeV"; `:179` K4.8 windows "all to 4.04 × 10¹⁰ GeV"; `:333`, `:472` the prior "log₁₀ M ~ U[3, log₁₀ 4.04 × 10¹⁰]" (`LOG_MI = math.log10(4.04e10)`); `:337` H1-SM "a scalar threshold below the instability scale". Under (E) the prior's top moves to 11.6 or 12.2, and the median of a class T mass from 10^6.8 to about 10^7.3 or 10^7.6 GeV (estimate). The P16 conclusion (`0003-…patch:206`) that at the median "its witness is invisible" only strengthens.
- `dessert-notes-2026-12-09/APPLY.md:13`: the correction of P20, "the bound r < 3e-8 assumes the barrier at the instability scale with the measured top mass". Under (E) the barrier moves with Λ_I; that bound would need recomputation.

## 6. Summary

- Λ_I is defined once, consistently: the first μ where the three-loop MS-bar λ(μ) turns negative (`src/dessert/engine.py:61`).
- **If the gap is a definition (D)**, nothing computed in dessert moves. Two things need words: the README and OWNER statements (rows 17, 18), which should name the quantity ("where λ_MS-bar turns negative"), and the literature note on 1610.01639 (row 23), which compares dessert's Λ_I with SMASH's.
- **If it is an engine error (E)**, the window tops move by the same factor (to ≈ 4 × 10¹¹ or ≈ 1.6 × 10¹² GeV), gate 2 of P10, gate G0 of P14 and `tests/test_engine.py:52` would fail, and every jump shrinks with the meter (≈ −36 % or ≈ −54 %). The qualitative verdicts survive: no F1 + F2 solution for SMASH, the scalaron and heavy neutrinos killed, no class T kill, ξ far above Higgs inflation's. The one verdict that becomes marginal at +1.6 decades is P14's "the read-out cannot close the gap alone".
- The engine reproduces Buttazzo's λ(M_Pl) to 2 × 10⁻⁵, which an error of 1.6 decades in Λ_I would violate by a factor of about 60 (estimate). This points to (D).

All "would move to" values are estimates by proportion and interpolation from the files named; none is a computation.

---

**Note of the lab manager (2026-12-09, after the run).** Section "points worth passing on" reads the engine's agreement with Buttazzo et al. as evidence for a difference of definition. The AVED agent of the same run checked the definition directly: SMASH uses λ = 0, as the engine does, and λ_eff = 0 closes only 0.79 of the 1.64 decades. So the gap is not a definition. Both agents agree that the engine is sound; the remainder is most likely on SMASH's side (its matching of y_t, not yet read). The scenario "engine error" in this audit therefore stays a list of what would move, not an expectation.
