# DESSERT

> 2026-12-14 scope update: [SEED integration and proposed controls](docs/seed-uv-integration.md). Existing hypotheses and sealed results are unchanged.


**Is the gap between the top quark and the Planck scale empty, and can that be tested?**

![SEED + foundation(lambda): does the Higgs coupling vanish at the Planck scale? Measured inputs, the running of lambda, the result, and the next test. A working hypothesis of 7 December 2026, not established physics.](assets/seed-lambda-figure.png)

Between the heaviest known particle (the top quark, 173 GeV) and the energy where gravity becomes as strong as the other forces (10¹⁹ GeV) lie seventeen orders of magnitude in which nothing has been observed. Physicists call that stretch *the desert*. Several predictions sealed in the parent project, [SEED](https://github.com/clickbytes/SEED), silently assume that it is empty. This repository takes that assumption, writes it as one number, and works out what can and cannot be tested about it.

> The repository is named `dessert`. The word *desert* is used for what is being looked for: the empty range of energies.

## The idea in four lines

```
λ(M_Pl) = λ_SM(M_Pl) + D
```

- λ is the strength of the Higgs field's interaction with itself. λ_SM(M_Pl) is its value at the Planck scale if only the known particles exist.
- D is what everything unknown adds on the way. "The desert is empty" means |D| < B, with the budget **B = 0.0019**.
- If λ vanishes at the Planck scale (the condition behind SEED's prediction E14, m_t(m_t) = 161.44 ± 0.29 GeV), then the top-quark mass is a **meter** for D.
- Today the meter reads D = +0.009 ± 0.005 in the charter's first estimate (about two standard errors from empty). Study P7 repeats it with the 2026 PDG average of the top mass and reads about +0.010, five budgets, 3.5 standard errors from zero (2.4 with an extra half GeV of doubt on the top-mass definition); the reading rests entirely on how the top mass is defined. A threshold scan of top-quark pairs at a future collider would narrow it to about ± 0.002.
- **FOUNDATION** is the name used across the lab's projects for the condition on the Higgs sector at the Planck scale: λ(M_Pl) = 0 (F1) and its rate of change β_λ(M_Pl) = 0 (F2). Here λ is the Higgs quartic, written λ_H elsewhere. The terms are fixed in the [glossary](https://github.com/clickbytes/clickbytes/blob/main/GLOSSARY.md); FOUNDATION on one page, with these findings, is [SEED's `docs/foundation.md`](https://github.com/clickbytes/SEED/blob/master/docs/foundation.md).

The full statement, with sources and limits, is the [charter](CHARTER.md). The rules that stop a miss from being explained away afterwards are [sealed](RULES.md).

## Where things stand

- [`STATUS.md`](STATUS.md): every study, its state, its gates, and the map of dependencies.
- [`OWNER.md`](OWNER.md): the same in plain words, one paragraph per study.

All twelve studies (P1 to P12) are closed (2026-12-08); the table in [`STATUS.md`](STATUS.md) is the authority. In plain words:

- **The instrument works** (P2, six gates). A comparison with GAMBIT's singlet (P12) agrees on the size of the effect to 1.5 %, but the scale of the minimum is a factor 2.6 off against an allowed 2; it closed with that gate failed by decision 0013 and validates nothing, so P2 remains the validation.
- **The meter reads positive** (P7): if λ vanishes at the Planck scale, the desert must supply about +0.010.
- **The simplest filler is ruled out** (P4, P9): a dark-matter particle tied to the Higgs, at 702 GeV, would have been seen by detectors by a factor of about 21.
- **Who can fill it** (P3, P9, P10, P11): bosons can, fermions cannot (heavy right-handed neutrinos move the meter the wrong way). A singlet with a vacuum value fills it at a portal coupling of about 0.06 at any mass from 1 TeV to the Planck scale. SMASH (a Peccei-Quinn field, heavy neutrinos, the axion) fills it with a jump of 0.0112 to 0.0116 at any m_ρ from 10⁸ GeV up to the Standard Model's instability scale, 4.0 × 10¹⁰ GeV. The scalaron of R² inflation gives a gradual push above about 3 × 10¹³ GeV of a size nobody fixes. **The axion is therefore an admissible filler, not an indicated one**: the data do not choose between these.
- **The second condition adds nothing** (P9, P10): once F1 is met by a resident, β_λ(M_Pl) is +7.0 × 10⁻⁵ at every mass of the resident, seven standard errors above zero, against +16.7 × 10⁻⁵ in the Standard Model alone. The shift comes from λ going to zero, not from where the resident sits. So F2 does not fix the resident's parameters, the Peccei-Quinn scale and the axion mass stay free, and F1 and F2 together predict no mass for this one resident with F2 evaluated at the Planck endpoint. Whether F2 should be demanded at all is open.
- **Neutrinos** (P5): an empty desert needs a nearly massless lightest neutrino, which gives Σm = 0.059 eV (normal ordering) or 0.100 eV (inverted); sealed as E15.
- **The far end is not clean** (P6): if the Higgs drives inflation, the step in λ is four to fifteen times the whole budget.
- **Scoring** (P8): the sealed rows fall into two camps by what they need of the desert; the rule for scoring them was fixed before any measurement arrives.

Nothing here is a discovery. The numbers say what the desert must contain if the FOUNDATION holds and what is already excluded; they do not say that it holds.

## Layout

| path | what it holds |
|---|---|
| [`CHARTER.md`](CHARTER.md) | what the project is, the formula, the budget, the ledger of candidates, the first eight work packages (P9 to P12 were added by decisions; see [`STATUS.md`](STATUS.md)) |
| [`FRAMEWORK.md`](FRAMEWORK.md) | how we work: the life of a study, the seven rules, reading levels, the review questions |
| [`RULES.md`](RULES.md) | the rules of the test, sealed |
| [`studies/`](studies/) | one folder per question: `study.toml`, `README.md`, then `PLAN.md`, `run.py`, `results.json`, `REPORT.md`, `REVIEW.md` |
| [`literature/`](literature/INDEX.md) | one note per paper, with the level at which it was read |
| [`sealed/`](sealed/README.md) | predictions and rules that may never change, with their hashes |
| [`decisions/`](decisions/README.md) | choices that are not physics |
| [`src/dessert/`](src/dessert/) | the instrument: beta functions, matching, the batched engine (CPU or GPU), the top-mass conversion |
| [`tools/dessert.py`](tools/dessert.py) | the audit, the generated views, `freeze`, `seal`, `new` |
| [`tests/`](tests/) | the engine pinned to printed numbers; the framework's own rules |
| [`data/`](data/README.md) | shared machine-readable inputs and outputs |
| [`upstream/seed/`](upstream/seed/) | SEED itself, a read-only git submodule pinned at the fork point (`git submodule update --init` after cloning) |
| [`PROVENANCE.md`](PROVENANCE.md) | what was carried over from SEED and how to see it in the history |

## Running it

Python 3.11 or newer with numpy and pytest.

```
python -m pytest -q                 # the engine against printed numbers, and the audit
python tools/dessert.py check       # the audit alone
python tools/dessert.py build       # regenerate STATUS.md, OWNER.md, literature/INDEX.md
```

A first calculation:

```python
from dessert import critical
print(critical.lam_planck(172.57, 125.20, 0.1180, 80.3692))   # lambda_SM at the Planck scale for a given top pole mass
print(critical.msbar_mass(125.20, 0.1180, 80.3692))           # the top mass at which it vanishes: 161.435 GeV
```

The GPU path is optional (`src/dessert/gpu/build.bat`, CUDA and Visual Studio build tools). Without it the engine runs in numpy and gives the same float64 numbers.

<!-- related:start · generated from the relations registry of clickbytes/clickbytes; do not edit -->
## Related projects

Projects of the same lab that this one continues, uses or is used by. The list is generated from [`relations.toml`](https://github.com/clickbytes/clickbytes/blob/main/relations.toml); the terms are in the [glossary](https://github.com/clickbytes/clickbytes/blob/main/GLOSSARY.md).

| Project | Relation | What it means here |
|---|---|---|
| [Mass Confusion](https://github.com/clickbytes/mass-confusion) | imported by | Q-0008 imports the closing reports of DESSERT's studies on dark matter (P4), neutrinos (P5) and one resident (P9); all three are closed. |
| [SEED](https://github.com/clickbytes/SEED) | continues | A fork by shared history from SEED commit b99c7de, with SEED as a read-only submodule. SEED states the condition; DESSERT studies what it assumes. |
| [SPECIAL-THEORY-OF-OBJECTIVITY](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY) | imported by | Its D4 shows that the FOUNDATION conditions F1 and F2 select couplings with one scalar and one heavy neutrino and predict no observable; DESSERT studies which third condition could. |
| [HRCM (time-matters)](https://github.com/clickbytes/time-matters) | sibling of | Siblings through SEED; no direct link between the two programmes. |

<!-- related:end -->

## What this project can and cannot do

- It **cannot prove** the desert empty: a heavy particle can change λ by a fixed step and leave no other trace below its mass.
- It **can falsify** it, one candidate at a time, and say by how much each discovery would move the meter.
- It **can turn a miss into a measurement**: if the future scan misses the predicted top mass, the size and sign of the miss say how much is in the desert.
- Most of the physics is prior art, cited in [`literature/`](literature/INDEX.md). What is new is the framing: one budget, one meter, and two rules fixed in advance.
- One analyst, working with an AI assistant. Papers were read by agents from the arXiv HTML; the level of each reading is recorded.

## Related research proposal

[Material time — threshold matching controls](docs/material-time.md) describes the proposed comparison and its limits.
