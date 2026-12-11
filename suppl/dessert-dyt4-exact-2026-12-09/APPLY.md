# Applying dessert-dyt4-exact-2026-12-09

Base: origin/main 531ad8e. Branch in the run: `fix/dyt4-exact` in `D:\work\run\dessert3` (not pushed).

```
git switch -c fix/dyt4-exact origin/main
git am path/to/0001-*.patch path/to/0002-*.patch
python tools/dessert.py build && python tools/dessert.py check && python -m pytest -q
```

- 0001: `notes/dyt4-exact/PREDICTION.md` alone (the prediction, before the change).
- 0002: `critical.dyt4` = y_tree x z_m^(4) x (alpha_s(M_t)/pi)^4, z_m^(4) = -859.96 (arXiv 1502.01030 eq. eq::zm4);
  new test `test_dyt4_is_the_exact_four_loop_term`; `literature/1502.01030.md` raised to L3 (and the rebuilt
  `literature/INDEX.md`); `notes/dyt4-exact/NOTE.md` with before/after critical masses.

Expected after applying: audit clean; pytest 1 failed, 25 passed, 2 skipped. The failure is
`test_critical_masses_of_seed_iteration_164` (M4 171.175 against the pinned 171.151; the MS-bar value is the centre
of sealed row E14, 161.435 -> 161.458). It is deliberately not fixed: the owner decides whether to keep the SEED chain
for E14 or move the pin. Lambda (`mu_cross`) does not use dyt4 (owner's decision).

Patch 0003 (added by the coordinator): documentation only, the citation label in qcd.py and the pole_mass docstring.
