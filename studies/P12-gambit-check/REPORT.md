# P12 report, attempt 3 (final): GAMBIT's singlet point with two-loop singlet running (state: closed with gate 3 failed, decision 0013)

Plan with amendments 1 and 2 frozen at `10d6c44f4a44` (decisions 0010 to 0012); code committed before the run. Earlier attempts: [`attempt-1/`](attempt-1/REPORT.md) and [`attempt-2/`](attempt-2/REPORT.md). **Converged** for the first time: the minimum is now located by golden section. **Gate 3 failed**, so the run is not a validation. Numbers [computed].

## 1. Gates, all attempts

| # | gate | attempt 1 (from M_t, 1 loop) | attempt 2 (from m_Z, 1 loop) | **attempt 3 (from m_Z, 2 loops, located minimum)** | target |
|---|---|---|---|---|---|
| 1 | calibration M_t | 173.97 | 173.97 | 173.97 GeV | 173.34 ± 6.84 |
| 2 | smallest λ, λ_hS 0.5 | 0.0240 ✓ | 0.0270 ✓ | **0.02651 ✓** (1.5 % from target) | 0.02611 ± 0.005 |
| 3 | log₁₀ scale of the minimum | 9.78 ✗ | 9.51 ✗ (grid) | **9.567 ✗** (located) | 9.146 ± 0.3 |
| — | converged | no | no | **yes** | |

Reported, not gates: GAMBIT's best-fit minimum is −0.018815 against −0.018797; the round trip M_t → m_Z → M_t closes to 1.3 × 10⁻¹⁵.

## 2. Reading

- **The size of the singlet's effect on λ agrees with GAMBIT to 1.5 %** once the conventions agree (decision 0010), the singlet's couplings are given at m_Z, and the singlet runs at two loops. This is the quantity every other study uses.
- **The scale of the minimum stays a factor 2.6 above GAMBIT's** (10^9.57 against 10^9.15). The tolerance allows a factor 2.
  - Two loops and the finer location together moved it by only +0.06 decades from attempt 2, so the named causes are exhausted.
  - What remains is not identified. Candidates: GAMBIT's two-loop Standard Model part, against our three loops; GAMBIT's pole and MS-bar matching (it takes the tree-level m_S as the pole mass, §4.4); its own grid. λ is flat to within about 10⁻³ over three decades here, so a difference of that size in the shape moves the position of the minimum by a decade.
- No study uses the scale of a flat minimum, so nothing closed depends on gate 3.

## 3. State

Decision 0012 made this the last attempt. P12 is **closed with gate 3 failed** under decision 0013: the failure is the finding, it is not relabelled, and P12 validates nothing. The two-loop singlet option stays in the instrument, off by default. It is validated against `sm.beta` and 1407.6015 and is available to any future study.
