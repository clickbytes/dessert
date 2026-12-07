"""Study P11: ledger v2, the scalaron row from 2008.01096 (PLAN.md, frozen)."""
from __future__ import annotations

import csv
import io
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from dessert import study  # noqa: E402

D, META = study.open_run(__file__)
path = D.parents[1] / "data" / "ledger.csv"
text = path.read_text(encoding="utf-8")
head, body = text.split("\n", 1)
assert head.startswith("# ledger v1"), head
rows = list(csv.reader(io.StringIO(body)))
open_rows = [i for i, r in enumerate(rows) if r[4] == "[open]"]
assert len(open_rows) == 1 and "scalaron" in rows[open_rows[0]][1], open_rows
i = open_rows[0]
old = [list(r) for r in rows]
rows[i][2] = "m_sigma = M_P/(2 sqrt(3 alpha)) >~ 3e13 GeV (2008.01096 eq. 4.2)"
rows[i][3] = ("0 at tree level and below m_sigma; above m_sigma a positive loop term set by the free ratio xi^2/alpha "
              "(size not printed; too large gives a Landau pole below M_Pl)")
rows[i][4] = "[cited, L2]"
rows[i][5] = "2008.01096 eqs. 2.30, 4.2; Sec. 4.1, 4.2"
assert all(rows[k] == old[k] for k in range(len(rows)) if k != i)
out = io.StringIO()
csv.writer(out, lineterminator="\n").writerows(rows)
path.write_text("# ledger v2 (study P11, 2026-12-07; v1 by P1): residents of the desert and their transfer to lambda(M_Pl); "
                "B = 0.0019\n" + out.getvalue(), encoding="utf-8", newline="\n")
line = f"P11: row {i} (scalaron) filled; {len(rows) - 2} other data rows unchanged; open rows left: 0"
print(line)
(D / "output.txt").write_text(line + "\n", encoding="utf-8", newline="\n")
study.record(D, META, [], {"row": rows[i], "open_rows_left": 0}, "cpu (assembly only)", True)
