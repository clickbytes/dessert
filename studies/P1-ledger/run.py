"""Study P1: assemble data/ledger.csv (version 1) from the closed studies (PLAN.md, frozen)."""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from dessert import study  # noqa: E402

D, META = study.open_run(__file__)
ROOT = D.parents[1]
B = 0.0019


def res(sid):
    d = next((ROOT / "studies").glob(f"{sid}-*"))
    r = json.loads((d / "results.json").read_text(encoding="utf-8"))
    return r


R = {s: res(s) for s in ("P3", "P4", "P5", "P6", "P10")}
reads = {s: r["read"] for s, r in R.items()}
p3, p4, p5, p6, p10 = (R[s]["numbers"] for s in ("P3", "P4", "P5", "P6", "P10"))
g1 = p3["summary"]["G1_band_lam_hS_by_M_S"]
g2 = p3["summary"]["G2_band_lam_hS_by_M_S"]
g4 = p3["summary"]["G4_band_dlam_by_M_J"]
w = p5["seesaw_log10_MN_at_B"]
jumps = p6["jumps_D"]
jb = sorted(abs(v) / B for v in jumps.values())
rows = [
    ["neutrino masses", "heavy right-handed neutrinos (seesaw)", "1e9 to 1e15 GeV",
     f"negative; |D| > B above 10^{w['1']:.2f} GeV (one) and 10^{w['3']:.2f} GeV (three) at m_nu 0.050 eV; cannot fill D_obs",
     "[computed]", "P5, P3 G3", "nothing directly"],
    ["neutrino masses", "light sterile neutrinos (nuMSM)", "below the electroweak scale",
     "0 (Yukawas below 1e-6: y^4 terms negligible)", "[arithmetic]", "hep-ph/0505013 (L2)", "SHiP"],
    ["dark matter", "thermal Z2 singlet through the Higgs portal", "70 GeV to 5 TeV",
     f"fills D_obs at lam_hS ~0.20-0.23; then excluded by direct detection by at least {p4['summary']['central']['min_R']:.1f} "
     f"(19.6 to 25.6 over D_obs +- sigma) or overcloses above ~700 GeV", "[computed]", "P4, P3 G1", "direct detection"],
    ["dark matter", "keV sterile neutrino (nuMSM)", "2 to 5 keV (2005)", "0", "[arithmetic]", "hep-ph/0503065 (L3)", "an X-ray line"],
    ["dark matter", "axion (PQ field, SMASH)", "f_A 3e10 to 1.2e11 GeV (E12)",
     "slow running 0 (lam_Hsigma <~ 1e-5); a tree-level jump delta at m_rho, free: F1 fixes delta(m_rho), see P10",
     "[cited, L2] + [computed]", "1610.01639, P10", "haloscopes"],
    ["matter surplus", "thermal leptogenesis", "lightest heavy neutrino >~ 5e8 GeV",
     f"0 unless above 10^{w['1']:.1f} GeV, then negative", "[cited, L2] + [computed]", "1608.05414, P5", "nothing directly"],
    ["matter surplus", "sterile-neutrino oscillations (nuMSM)", "GeV", "0", "[arithmetic]", "hep-ph/0505013 (L2)", "SHiP"],
    ["inflation", "the Higgs with coupling xi", "M_P/xi: 1.6e15 (xi 1500) to 1.6e17 GeV (xi 15)",
     f"a free jump; the printed sizes move D by {jb[0]:.1f} to {jb[-1]:.1f} B, sign not fixed", "[computed] on [cited, L2]",
     "P6, 1412.3811", "r"],
    ["inflation", "the scalaron of R^2 inflation", "3.1e13 GeV (SEED iteration 160)", "not read", "[open]", "-", "r"],
    ["gravity", "Planck-suppressed operators", "M_Pl", "none on the running; can change the vacuum lifetime by hundreds of orders",
     "[cited, L1 or above]", "1307.5193", "nothing"],
    ["(fills the meter)", "real singlet with a vacuum value (lam_s 0.1)", "1e3 to 1e18 GeV",
     f"fills D_obs at lam_hS ~{min(v[0] for v in g2.values()):.3f} to {max(v[1] for v in g2.values()):.3f}, at any mass",
     "[computed]", "P3 G2", "Higgs-coupling and mixing measurements if light"],
    ["(fills the meter)", "a tree-level jump at M_J", "1e3 to 1e18 GeV",
     f"fills D_obs with delta lambda ~{min(v[0] for v in g4.values()):.3f} to {max(v[1] for v in g4.values()):.3f}",
     "[computed]", "P3 G4", "-"],
]
for r in rows:
    assert "[memory]" not in r[4]
out = ROOT / "data" / "ledger.csv"
with open(out, "w", newline="\n", encoding="utf-8") as f:
    f.write("# ledger v1 (study P1, 2026-12-07): residents of the desert and their transfer to lambda(M_Pl); B = 0.0019\n")
    wr = csv.writer(f, lineterminator="\n")
    wr.writerow(["fact", "resident", "mass", "transfer", "tag", "source", "who sees it"])
    wr.writerows(rows)
lines = [f"P1: {len(rows)} rows written to data/ledger.csv; studies read: {reads}"]
print(lines[0])
(D / "output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
study.record(D, META, [], {"rows": len(rows), "studies_read": reads}, "cpu (assembly only)", all(reads.values()))
