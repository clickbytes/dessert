# 0001: Fork from SEED, with a new way of working

Date: 2026-12-07. Decided by: the owner (the request), with the choices below made by the analyst and open to revision.

## The request

A repository in `../dessert/`, with a research structure, if possible a fork of SEED; a different, better framework of work may be adopted.

## Choices

1. **A fork by shared history.** The branch `main` starts at SEED's commit `b99c7de` (tag `seed-fork-point`). The first commit after it removes what is not needed and moves what is. Reason: every inherited file keeps its history, and the fork point is one command away. Alternative considered: a fresh repository with a provenance note only (cleaner log, but the origin of each formula would rest on prose).
2. **The name.** `dessert`, as the owner wrote it. The subject is the *desert* (the empty range of energies); the charter keeps that word for the physics.
3. **One folder per study instead of ten hand-kept records.** See [`../FRAMEWORK.md`](../FRAMEWORK.md) section 7 for each change and its reason.
4. **Rules enforced by a tool.** Frozen plans, gates, sealed files and reading levels are checked by `tools/dessert.py check` and by the test suite.
5. **The compiled GPU library is not committed.** It is built locally; the CPU path gives the same float64 numbers.

## Settled later the same day

- **Published** on GitHub as `clickbytes/dessert` at the owner's instruction, created **private**: the owner gave no visibility, and private can be made public with one command while the reverse cannot be undone. Whether it becomes public is still the owner's call.
- **Name:** `dessert` stays. The word *desert* is used for what the project looks for (the empty range of energies); *dessert* is only the repository's name.
- **Fork on GitHub:** an account cannot fork its own repository, so the relation to SEED is the shared history plus the submodule of decision 0002, not GitHub's "forked from" label.
