# P11 plan: the scalaron row of the ledger

Written 2026-12-07, after reading 2008.01096 (L2) and before writing the row.

## What is built

`run.py` reads `data/ledger.csv` (v1, from P1). It checks that exactly one row has the tag [open] and that this row is the scalaron. It replaces only that row with:
- transfer: "0 at tree level and below m_sigma; above m_sigma a positive loop term set by the free ratio xi^2/alpha (size not printed)";
- tag: [cited, L2];
- source: 2008.01096 eqs. 2.30, 4.2, Sec. 4.1 and 4.2.

It writes the result as v2, with the header line naming P11. Every other row must come out byte-identical; the script asserts this.

## Rule

No number from memory. The mass bound m_σ ≳ 3 × 10¹³ GeV is quoted from eq. 4.2. No gates.

## What this does not decide

The size of the transfer.
