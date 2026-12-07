# 0002: SEED as a read-only submodule

Date: 2026-12-07. Decided by: the owner ("tam zrob submodul mialem na mysli": the fork he meant is a submodule).

## Choice

SEED is added at `upstream/seed/`, pinned at `b99c7de` (the fork point, from which every inherited file was taken). It is in addition to the shared history of decision 0001, not instead of it: the history keeps the origin of each inherited line; the submodule gives the files that were not carried over.

## Why pinned at `b99c7de` and not at SEED's master

The inherited code and the sealed rows are those of `b99c7de`. A pin at a later commit would let the reference move under the tests. SEED's later commit (`95e2426`) only adds a pointer to this repository.

## Rules

- Read-only. A result that bears on a SEED row is reported in SEED by its owner's decision.
- The pin moves only by a commit that adds a decision file saying why. `tools/dessert.py check` fails if the checkout differs from the pin or the submodule is not initialised.
- `upstream/` is excluded from the audit's link check (SEED has its own audit).

## Consequence

A fresh clone needs `git submodule update --init`. A clone with `--recurse-submodules` does it at once.
