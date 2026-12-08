# 0016: the programme BIG UNKNOWN runs inside this repository

Date: 2026-12-08. Asked for by the owner in conversation ("execute this plan, you may do everything, we work only in this project"); written up by the assistant. It takes effect when the owner merges the pull request that adds it.

## Choice

- The assignment BIG UNKNOWN (the brief `suppl/BIG-UNKNOWN-AGENT-PROMPT-2026-12-08 (2).md`) is carried out here, in DESSERT, and not in a new repository. Its working files live in [`programme/`](../programme/README.md): the knowledge table (phase 0), the search design (phase 1) and the roadmap.
- Every computation is still a study (`studies/P16-…` onwards) with a frozen plan, gates and a report. The programme adds no new kind of object; it orders studies.
- **Priors** (brief, section 7): equal across the classes of hypotheses; a resident's mass log-uniform from its witness bound to the instability scale; the meter D flat in [0, 0.03]. The owner set no other.
- **Data**: every run appends one line to [`programme/runs.jsonl`](../programme/runs.jsonl) (written by `dessert.study.record`): study, date, plan hash, code commit, device, gates, whether it may be read. Raw outputs stay in the study folder. A run that failed a gate is recorded too.
- **Compute**: CPU in float64 with as many processes as the machine has (16 threads). The GPU path is used only in float64 (`engine.run(precision=64)`, checked against the CPU by `tests/test_engine.py`); a float32 search needs its own plan and a float64 recheck of every candidate it keeps.
- **Stops** (brief, section 9): the owner waived the stops after phases 0 and 1 for this session. The remaining stops stand: no push to a default branch, no claim of 10 bits or more, no change to a sealed file, and a plan is never changed after its results were seen.

## Limits

- The repository `../big-unknown` (titled "long-shot") already holds a frozen plan for space A (point conditions). It is read, not edited. Its plan is not reused as frozen: its positive control (λ = 0 must be a hit at the measured point within 2σ) cannot pass with today's inputs, because the measured point is 3.5σ from λ(M_Pl) = 0 (P7 row A). Study P18 states space A in a form whose control can pass (the top mass hidden and predicted).
- Files the brief names but that are not in reach (`inverse-ceremony/`, `long-shot-PLAN-2026-12-08.md`, `H0-czy-mamy-wszystko-2026-12-08.md`) are not used; their rows in the knowledge table are marked "not checked".
