# Patch: notes/n-bound, the meter's bound on M_N against the light mass (2026-12-09)

Three commits on branch `notes/n-bound` from main 531ad8e (a04a76a plan and prediction, af3029b script and output, 03c8ab0 NOTE). Adds only `notes/n-bound/` (PLAN.md, run.py, output.txt, NOTE.md); changes nothing else, `sm.py` untouched. A note, not a numbered study: number it if you want it as one.

    git checkout -b notes/n-bound main
    git am 000*.patch
    python tools/dessert.py check      # audit: clean
    python -m pytest -q                # 25 passed, 2 skipped

To rerun: `python notes/n-bound/run.py` (about 2.5 minutes; rewrites output.txt).

Result: M_N,max falls from 10^15.61 (one N) / 10^15.31 (three N) at m_nu = 0.001 eV to 10^13.47 / 10^13.16 at 0.1 eV, reproducing P5's 13.787 / 13.478 at 0.0502 eV; never below the thermal-leptogenesis floor (about 10^9.3 GeV, a pointer to check).
