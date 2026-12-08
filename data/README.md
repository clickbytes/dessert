# Data

Machine-readable inputs and outputs that more than one study uses. Each file names its source in its first comment line or in a neighbouring `.md`.

| file | what | written by |
|---|---|---|
| `ledger.csv` | the residents of the desert with their transfers to λ(M_Pl), version 2 (v1 by study P1, the scalaron row by P11; version 0 is the table of [`CHARTER.md`](../CHARTER.md) section 4); every row tagged | studies P1 and P11 |
| `P3-G1-singlet-Z2.csv` | D on M_S × λ_hS, real singlet without a vacuum value, λ_s = 0.1 | study P3 |
| `P3-G2-singlet-vev.csv` | the same with the tree-level jump of a vacuum value | study P3 |
| `P3-G3-neutrinos-N1.csv`, `P3-G3-neutrinos-N3.csv` | D on M_N × m_ν for one and three heavy neutrinos | study P3 |
| `P3-G4-jump.csv` | D on M_J × δλ | study P3 |
| `generated/SMS.model`, `generated/SMS_RGEs_pyrate.py` | the PyR@TE 3 model of the Standard Model plus a real Z2 singlet and its generated two-loop RGEs, unedited (decision 0012) | PyR@TE 3, commit 04b219c |

Columns of the P3 files: the two parameters, D = λ(M_Pl) − λ_SM(M_Pl), the equivalent shift of the critical top pole mass in GeV, and a perturbativity flag (1 = every coupling below 4π up to M_Pl).
