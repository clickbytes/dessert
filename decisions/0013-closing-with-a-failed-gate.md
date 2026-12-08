# 0013: a study may close with a failed gate when that failure is its finding; P12 closes this way

Date: 2026-12-08. Taken under the owner's standing answer of 2026-12-08, "wybieraj zawsze coś co posuwa nas do przodu w badaniach" (decision 0011).

## Problem

The states are cumulative (FRAMEWORK section 2), so `closed` implied that every gate had passed. P12 is a check of the instrument against GAMBIT. Its gate 3 failed in all three agreed attempts (decision 0012 made the third the last). Its finding is that failure, together with the agreement of gate 2. Under the old rule P12 could only stay at `planned` for ever, or be rescued by moving a tolerance after the data. The repository forbids the second, and the first leaves a finished study looking unfinished.

## Choice

- A study may be `closed` with one or more gates `failed` if `study.toml` carries `closed_with_failed_gates = "<number of a decision>"`, that decision exists, and REPORT.md and REVIEW.md exist (FRAMEWORK section 2, added text; `tools/dessert.py check`).
- A gate that failed stays `failed`. It is never relabelled, and a study closed this way validates nothing. No other study may cite it as a validation.
- **P12 closes under this decision.** Gate 2 passed in every attempt (effect size within 1.5 % in attempt 3). Gate 3 failed in every attempt (scale of the minimum a factor 2.6 off against an allowed 2). The instrument's validation remains P2's alone.

## Limits

This does not allow closing a study whose gates failed because of an error in the code or a misread source. Such a study is repaired by a new attempt under a decision, as P2 was.
