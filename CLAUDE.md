# Notes for an AI assistant working in this repository

- Read [`FRAMEWORK.md`](FRAMEWORK.md) before any work, and [`STATUS.md`](STATUS.md) to see where each study stands.
- All repository content is in English. The owner is not a mathematician: every study needs its plain paragraph.
- Never edit a generated file (`STATUS.md`, `OWNER.md`, `literature/INDEX.md`), a sealed file (`sealed/`, `RULES.md`) or a frozen `PLAN.md` (append a dated amendment and freeze again; never after a run).
- Order of work in a study: literature notes, then `PLAN.md`, then `python tools/dessert.py freeze <id>`, then commit, then the run.
- After every change: `python tools/dessert.py build`, `python tools/dessert.py check`, `python -m pytest -q`. Commit only when both are clean.
- Do not edit the formulas in `src/dessert/sm.py`; the tests pin them to SEED's printed numbers and the CUDA kernel is generated from them.
- A number recalled from memory is a pointer to what must be read. It never enters a result, a gate or a sealed file.
- `upstream/seed/` is SEED as a read-only submodule. Read it, cite it by path, never edit it; after a clone run `git submodule update --init`.
- The GPU library is built locally (`src/dessert/gpu/build.bat`); float32 results are for searching only.
