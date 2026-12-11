# Patch for the owner of dessert (2026-12-09)

One patch, `0001-*.patch`, made against `main` at 531ad8e (CONTRIBUTORS.md, #5). Nothing was pushed to dessert.

    git switch -c notes-2026-12-09
    git am path/to/0001-*.patch
    python tools/dessert.py build && python tools/dessert.py check && python -m pytest -q

What it does:
- README, the line on the second condition: "F1 and F2 together predict no mass" becomes "... for one resident", with one sentence on the second resident (THEORY-OF-OBJECTIVITY L11) and its dependence on the end scale.
- New file `sealed/E15-note-2026-12-09.md`: what E15 tests (the νMSM's premise, the literally empty desert) and what it does not (an empty desert by the meter with a seesaw below about 10^13.5 GeV). It names E15 and changes nothing in it. It is not sealed; sealing it is your decision.

Not in this patch: the correction of P20, because P16 to P20 are not in the workspace. The text for it: "the bound r < 3e-8 assumes the barrier at the instability scale with the measured top mass; at a top mass near 171 GeV there is no barrier, so the test should read: r detected and a top mass of 172.6 GeV means the desert is populated."
