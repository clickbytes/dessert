# Apply the BIG UNKNOWN branch to clickbytes/dessert

Thirteen commits on top of `p15-residents` (after the P14 and P15 patches). Each plan is committed before its run, so the audit sees the right order.

    git checkout p15-residents
    git checkout -b big-unknown
    git am 000*.patch
    python tools/dessert.py check
    python -m pytest -q

Contents: 0001 decision 0016, `programme/` (knowledge table, run registry), P16 plan; 0002 P17 plan with the note on 2603.28865 (L3); 0003 P16 and P17 runs, reports, reviews; 0004 P18 plan; 0005 P18 run, P14 and P15 reviews (both closed), second readings of three literature notes; 0006 P13 plan with notes on 1707.01107 and 1803.04027 (L3); 0007 P13 run (P13 keeps its own number: it was registered by decision 0014); 0008 literature (2607.09861 §2.4 at L3); 0009 knowledge row K5.9 (α_s); 0010 literature to L3 (1711.10391 appendix D.4.1, 2211.07505) and K5.10; 0011 gravitational-wave witnesses closed by citation (K5.11); 0012 the programme's end state; 0013 renumbering P16, P17, P18 to P21, P22, P23.

**Numbering.** Patch 0013 renumbers these studies to P21 (witness matrix), P22 (meter C) and P23 (point conditions), after the owner's P16 to P20. The ids in study.toml and all references change; the folder names (`studies/P16-witness-matrix`, `P17-meter-c`, `P18-point-conditions`), the frozen PLAN.md files and the run records keep the old number, because the audit checks the order of plan and results by path. Each README says so. If the owner's own P16 to P20 folders use the same slugs, rename one set by hand after applying.

To rerun: `python studies/P16-witness-matrix/run.py` (23 minutes on 16 threads), `python studies/P17-meter-c/run.py` (a minute), `python studies/P18-point-conditions/run.py` (about an hour; the error estimates run on one thread).
