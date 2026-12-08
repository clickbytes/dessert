# How we work here (framework v1)

This repository was started from SEED and keeps what worked there: read first, decide before looking, record what failed. It changes how that is enforced. In SEED the rules lived in prose and each iteration touched about ten record files by hand. Here the rules are checked by a tool, and each piece of work lives in one folder.

## 1. The four objects

| object | where | what it is |
|---|---|---|
| **study** | `studies/<id>-<slug>/` | one question with its plan, its run and its answer |
| **source** | `literature/<arXiv id>.md` | one note per paper: what was read, at which level, and the quotes used |
| **sealed file** | `sealed/` | a prediction or a rule that may never change (its hash is recorded) |
| **decision** | `decisions/NNNN-*.md` | a choice that is not physics: scope, name, method, the owner's rulings |

Everything else (`STATUS.md`, `OWNER.md`, `literature/INDEX.md`) is generated from these. Nobody edits a generated file.

## 2. The life of a study

```
idea → reading → planned → validated → run → closed
```

| state | what exists | what the tool checks |
|---|---|---|
| idea | `study.toml`, `README.md` with the question | the fields are filled; dependencies exist |
| reading | notes in `literature/` | every note has its level |
| planned | `PLAN.md`, frozen | the hash of `PLAN.md` equals the frozen one |
| validated | the instrument passed its gates | every gate is `passed`; each gate rests on a source read at L3 or L4 |
| run | `run.py`, `output.txt`, `results.json` | the results carry the frozen plan's hash; the plan was committed before the results |
| closed | `REPORT.md`, `REVIEW.md` | both exist |

A study may stop early: "closed by citation" when the reading already answers the question. It then needs no plan, but it still needs the report and the review. In `study.toml` this is `status = "closed"` with `closed_by = "citation"`.

A study whose failed gate *is* its finding (a check of the instrument against a publication that does not agree after the agreed attempts) may close with that gate `failed`. It needs a decision that says so; `study.toml` names it with `closed_with_failed_gates = "<decision number>"`, and the report states plainly that the gate failed. The failed gate is never relabelled; it validates nothing (decision 0013).

## 3. The seven rules

1. **Read first.** Before a plan is written, the nearest published work is read and noted. If it already answers the question, the study closes by citation.
2. **Decide before looking.** `PLAN.md` fixes the statistic, the gates with their tolerances, and what each outcome will mean. `python tools/dessert.py freeze <id>` records its hash; the plan is committed before any run. A run script starts with `open_run(__file__)`, which refuses to run on an unfrozen or altered plan.
3. **Gates before results.** A gate is a printed number that the instrument must reproduce. If a gate fails, nothing is read from the run. Gates are written in the plan with their source and tolerance, and the run reports each as pass or fail.
4. **Say how you know.** Every number in a report carries one of four tags:
   - **[cited, Ln]**: from a paper, with the level at which it was read (table below);
   - **[computed]**: from a run whose gates passed;
   - **[arithmetic]**: worked by hand from cited formulas, shown in full;
   - **[memory]**: recalled, not read. Allowed only as a pointer to what must be read; never in a result.
5. **Never change, only add.** Sealed files are never edited. A frozen plan is amended only by appending a dated section and freezing again; the old hash stays in the history. After a run, the plan is not touched: deviations go into the report.
6. **Attack before closing.** `REVIEW.md` answers a fixed set of hostile questions (section 5). A study that cannot answer them stays open.
7. **Say it plainly.** Each study carries a short paragraph without formulas (`plain` in `study.toml`). `OWNER.md` is built from these. If the paragraph cannot be written, the study is not understood yet.

## 4. Reading levels

| level | meaning | may support |
|---|---|---|
| L1 | abstract only | a pointer, a motivation |
| L2 | part of the text, read by an agent | a statement in a report, marked as partial |
| L3 | full text, read by an agent from the arXiv HTML | a gate, a sealed prediction |
| L4 | own reading of the source, equations checked against the PDF | anything |

How these map to the lab's other projects (the research compendia built on research-boilerplate; the full glossary is at [clickbytes/clickbytes](https://github.com/clickbytes/clickbytes/blob/main/GLOSSARY.md)):

| here | compendium | note |
|---|---|---|
| study (P1 to P12) | a question (Q-) and the iterations (I-) that answer it | a study keeps its question, plan, run and review in one folder |
| a sealed prediction (E1, E14, E15) | a claim (C-) with a sealed hash | the sealing here is by sha256 in `sealed/SEALS.sha256` |
| a note in `literature/` | a source (S-) | L1 = abstract; L2 = extract or secondary; L3 = full text read by an agent; L4 = own reading. A compendium's "not read" has no note here |
| a decision (`decisions/`) | a decision (D-) | not to be confused with THEORY-OF-OBJECTIVITY's propositions D1 to D4 |

DESSERT does not use the compendium template (`build.py`, `research.py`): other projects depend on its study numbers and reports. The mapping is how a reader of one finds the other.

A formula that enters code must be at L3 or better, and its conversion to the house convention ([`src/dessert/conventions.py`](src/dessert/conventions.py)) must be shown.

## 5. The review questions

`REVIEW.md` answers each in a sentence or two.

1. What is the most boring explanation of this result?
2. What did we choose after seeing data, and how much could that choice have moved the answer?
3. Which published work is closest, and what exactly do we add to it?
4. Which input, if wrong by its stated error, changes the conclusion?
5. What result would have made us conclude the opposite, and was it possible?
6. What does this study not show that a reader might think it shows?

## 6. One edit, then the tool

After any change to a study:

```
python tools/dessert.py build     # regenerate STATUS.md, OWNER.md, literature/INDEX.md
python tools/dessert.py check     # the audit
python -m pytest -q               # the audit again, plus the engine's regression tests
```

A change is ready to commit when the audit is clean and the tests pass.

## 7. What changed from SEED, and why

| in SEED | here | why |
|---|---|---|
| about ten records edited by hand per iteration (probe row, negatives, leads, plan graph, tree, changelog, handoff, checkpoint) | one folder per study; the views are generated | the records drifted apart and cost more than the work |
| "plan committed before the run" as a habit | the plan's hash is frozen, the run refuses an altered plan, and the audit checks the commit order | the rule that protects against self-deception should not depend on memory |
| gates printed by scripts | gates listed in `study.toml` with source, target and tolerance, and reported in `results.json` | a reader can see every gate of the project in one table |
| reading tables repeated in each iteration | one note per paper, with a level, reused by every study | the same paper was described several times, at different levels |
| reviews every few dozen iterations | six fixed questions before a study closes | problems were found late |
| the owner's checkpoint written by hand | `OWNER.md` generated from each study's plain paragraph | it was the record most often out of date |
| "rows are added, never changed" by convention | sealed files with recorded hashes | the audit can prove it |

## 8. What the framework does not do

- It does not make a result true. It makes it hard to move the goalposts unnoticed.
- It does not replace reading the source. L3 is an agent's reading; anything that would be published should be raised to L4 first.
- It does not rank studies. The order is a decision ([`decisions/`](decisions/)).
