# Applying the patches dessert-yt-4loop-2026-12-09

Two commits on top of clickbytes/dessert `origin/main` (base given below), branch `notes/yt-4loop`. They add only
`notes/yt-4loop/` (PLAN.md first, alone; then run.py, output.txt, NOTE.md). No study, gate, sealed file or
`src/dessert/sm.py` is touched.

```
git fetch origin && git switch -c notes/yt-4loop origin/main
git am D:/Git/physics/dessert/suppl/dessert-yt-4loop-2026-12-09/*.patch
python tools/dessert.py check      # audit: clean (checked 2026-12-09)
python -m pytest -q                 # 25 passed, 2 skipped (checked 2026-12-09)
python notes/yt-4loop/run.py        # optional: regenerates output.txt (about 2 to 3 minutes on CPU)
```

The order of the two commits is the evidence that the prediction was written before the run; apply with `git am`
(not as a squashed diff) to keep it.
Base: origin/main at 531ad8e
