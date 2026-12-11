# Patch: literature/1307.3536.md, instability scales (2026-12-09)

One commit (cdf368e on branch `notes-1307-3536`, from main 531ad8e). Changes only `literature/1307.3536.md`:
adds section 4.3 of Buttazzo et al. (Lambda_V and eq. 67; Lambda_lambda ~ 2 Lambda_V; Lambda_I ~ 13 Lambda_V),
quoted from the arXiv PDF v4, p. 20; one line saying dessert's Lambda_I (`engine.py` `mu_cross`) is their
Lambda_lambda; `title_checked = true` (matches arXiv). Level stays L3.

Apply:

    git checkout -b notes-1307-3536 main
    git am 0001-literature-1307.3536.md-the-instability-scales-of-se.patch
    python tools/dessert.py build     # INDEX.md row is unchanged (title and level did not change)
    python tools/dessert.py check     # audit: clean
    python -m pytest -q               # 25 passed, 2 skipped
