# Where this repository comes from

DESSERT is a fork of [SEED](https://github.com/clickbytes/SEED). Its git history is SEED's history up to commit `b99c7de` (2026-12-07, "Iteration 165: charter of project DESERT"), tagged here as `seed-fork-point`. Everything after that tag is this project.

```
git log seed-fork-point..          # only this project's history
git diff seed-fork-point -- <path>  # what changed in an inherited file
```

SEED searched for shared structure across physical laws. In 165 iterations it sealed fourteen predictions; five of them carry the Higgs self-coupling to the Planck scale and assume that nothing in between changes its running. This repository takes that one assumption and studies it. "Iteration N" in any file here means an iteration of SEED.

## What was carried over

| here | from SEED (at `b99c7de`) | change |
|---|---|---|
| `CHARTER.md` | `docs/desert-project.md` | links and one status sentence |
| `src/dessert/sm.py` | `experiments/2026-12-07-iter134/rge134.py` | the function `beta` unchanged; the helpers `run` and `couplings` dropped |
| `src/dessert/matching.py` | `experiments/2026-12-07-iter146/match146.py`, `start` | vectorised; same numbers |
| `src/dessert/engine.py` | `src/seed/rgegpu/__init__.py` | imports only |
| `src/dessert/gpu/rge_gpu.cu`, `build.bat` | `src/seed/rgegpu/` | one comment line each |
| `src/dessert/gpu/gen_kernel.py`, `beta.cuh` | `src/seed/rgegpu/` | imports; `beta.cuh` regenerated (same arithmetic, new header line) |
| `src/dessert/qcd.py`, `critical.py` | `experiments/2026-12-07-iter164/short_distance.py` | the functions only; the run and its gates stay in SEED |
| `sealed/E1.md`, `sealed/E14.md` | rows E1 and E14 of `docs/predictions.md` | verbatim |
| `literature/*.md` (25 notes) | the reading table of `docs/iterations/iter-165.md` | one file per paper; levels assigned from "full / part / abstract" |
| `tests/test_engine.py` | `tests/test_rgegpu.py` | plus the printed numbers of iterations 146 and 164 |

The port is checked by `tests/test_engine.py` against numbers that SEED printed: λ(M_Pl) = −0.01436 at the reference point of Buttazzo et al.; the critical pole mass 170.972 GeV (three loops) and 171.151 GeV (four loops); m_t(m_t) = 161.435 GeV, the centre of E14.

## What was left behind

Everything else: SEED's law corpus, the atlas, the search tools, 165 iteration records, the plan graph, the leads and negatives. They stay in SEED and are cited from here by iteration number. The other twelve sealed rows stay in SEED's `docs/predictions.md`; study P8 will read them there.

## What is new here

`FRAMEWORK.md` (the way of working), `RULES.md` (sealed), `tools/dessert.py` (the audit and the generated views), `src/dessert/study.py` and `conventions.py`, the eight study folders, and this file.

## SEED as a submodule

The whole of SEED (its 165 iteration records, the other twelve sealed rows, the plan graph, the leads and negatives) is available read-only at [`upstream/seed/`](upstream/seed/), a git submodule pinned at `b99c7de`, the fork point. After a fresh clone: `git submodule update --init`. The pin moves only by a commit that says why (a new file in [`decisions/`](decisions/)); the audit fails if the checkout differs from the pin. Nothing in `upstream/` is edited from here.

Use: cite a SEED file by its path under `upstream/seed/`, for example the sealed envelope at `upstream/seed/docs/predictions.md`. Study P8 reads the twelve other rows there.

## Relation to SEED from now on

- SEED is not changed by work here. A result that bears on a SEED row is reported there as an outcome line, by its owner's decision.
- The remote `seed` and the submodule both point at SEED. Nothing is merged from it automatically: after the fork point the two trees share almost no files.
- GitHub does not allow an account to fork its own repository, so on GitHub this is an ordinary repository with shared history, not a labelled fork.
