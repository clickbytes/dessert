# Sealed files

A file in this folder never changes after it is listed in [`SEALS.sha256`](SEALS.sha256); the audit (`python tools/dessert.py check`) fails if its hash moves. A correction is a new file that names the one it supersedes.

| file | what it is |
|---|---|
| [`E1.md`](E1.md) | SEED's prediction of the critical top pole mass, copied verbatim |
| [`E14.md`](E14.md) | the same condition for the short-distance mass m_t(m_t); the project's budget B is its width |
| [`E15.md`](E15.md) | the light neutrinos of an empty desert (P5): normal ordering Σm_ν = 0.0589 eV, m_ββ 1.5 to 3.7 meV |
| [`P8-scoring-rule.md`](P8-scoring-rule.md) | how the two camps are scored in bits (P8), fixed before any new measurement |
| [`../RULES.md`](../RULES.md) | the rules of the test: no rescue, the sum rule, one convention |

To seal a new file: `python tools/dessert.py seal sealed/<name>.md`.
