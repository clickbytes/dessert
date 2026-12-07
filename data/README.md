# Data

Machine-readable inputs and outputs that more than one study uses. Each file names its source in its first comment line or in a neighbouring `.md`.

| file | what | written by |
|---|---|---|
| `ledger.csv` | the residents of the desert with their transfers to λ(M_Pl), version 1 (version 0 is the table of [`CHARTER.md`](../CHARTER.md) section 4); every row tagged | study P1 (`studies/P1-ledger/run.py`) |
| `P3-G1-singlet-Z2.csv` | D on M_S × λ_hS, real singlet without a vacuum value, λ_s = 0.1 | study P3 |
| `P3-G2-singlet-vev.csv` | the same with the tree-level jump of a vacuum value | study P3 |
| `P3-G3-neutrinos-N1.csv`, `P3-G3-neutrinos-N3.csv` | D on M_N × m_ν for one and three heavy neutrinos | study P3 |
| `P3-G4-jump.csv` | D on M_J × δλ | study P3 |

Columns of the P3 files: the two parameters, D = λ(M_Pl) − λ_SM(M_Pl), the equivalent shift of the critical top pole mass in GeV, and a perturbativity flag (1 = every coupling below 4π up to M_Pl).
