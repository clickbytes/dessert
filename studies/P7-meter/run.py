"""Study P7: the meter D_obs = -lambda_SM(M_Pl) with its budget (PLAN.md, frozen). Run: python studies/P7-meter/run.py"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from dessert import critical, engine, matching, qcd, study  # noqa: E402

D, META = study.open_run(__file__)
N, SEED, B = 20000, 7, 0.0019
AS, SAS = 0.1180, 0.0009
MH, SMH = 125.20, 0.11
MW, SMW = 80.3692, 0.0133
REF = (173.34, 125.15, 0.1184, 80.384)


def lam(Mt, Mh, a3, MW_, dlam=0.0, dyt=0.0, steps=800, four=False):
    Mt = np.atleast_1d(np.asarray(Mt, dtype=float))
    extra = critical.dyt4(Mt, np.broadcast_to(np.asarray(a3, dtype=float), Mt.shape)) if four else 0.0
    X = matching.start(Mt, Mh, a3, MW_, dlam, dyt + extra)
    return engine.run(X, Mt, steps=steps, device="cpu")["x"][:, 4]


def pole_from_msbar(m, a3):
    return m * (1 + qcd.series(qcd.alpha6(m, a3), 4))


# gates
g = [study.Gate(x["name"], x["target"], x["tolerance"]) for x in META["gate"]]
g[0].check(lam(*REF)[0])
g[1].check((lam(REF[0] + 1, *REF[1:])[0] - lam(REF[0] - 1, *REF[1:])[0]) / 2)
g[2].check((lam(REF[0], REF[1], REF[2] + 0.0007, REF[3])[0] - lam(REF[0], REF[1], REF[2] - 0.0007, REF[3])[0]) / 2)
g[3].check((lam(REF[0], REF[1] + 1, REF[2], REF[3])[0] - lam(REF[0], REF[1] - 1, REF[2], REF[3])[0]) / 2)

rng = np.random.default_rng(SEED)
z = {k: rng.standard_normal(N) for k in ("mt", "as", "mh", "mw", "dl", "dy")}
a3 = AS + SAS * z["as"]
common = dict(Mh=MH + SMH * z["mh"], a3=a3, MW_=MW + SMW * z["mw"], dlam=matching.DLAM_TH * z["dl"],
              dyt=matching.DYT_TH * z["dy"])


def row(Mt_central, Mt_draws, four=False, steps=800, kw=None):
    c = -lam(Mt_central, MH, AS, MW, steps=steps, four=four)[0]
    d = -lam(Mt_draws, steps=steps, four=four, **(kw or common))
    return c, float(np.std(d)), d


ms = 162.5 + np.where(z["mt"] > 0, 2.1, 1.5) * z["mt"]
rows = {
    "A": (172.60, 172.60 + 0.27 * z["mt"]),
    "A'": (172.60, 172.60 + math.hypot(0.27, 0.5) * z["mt"]),
    "B": (float(pole_from_msbar(162.5, AS)), pole_from_msbar(ms, a3)),
}
out, lines, converged = {}, [], True


def say(s=""):
    print(s)
    lines.append(s)


say("P7: the meter, CPU float64, 800 steps (convergence against 1600)")
for gg in g:
    say(gg.line())
say()
for k, (c, draws) in rows.items():
    cen, sd, _ = row(c, draws)
    cen2 = -lam(c, MH, AS, MW, steps=1600)[0]
    ok = abs(cen - cen2) < 0.01 * sd
    converged &= ok
    cen4, sd4, _ = row(c, draws, four=True)
    out[k] = {"top_pole_central_GeV": c, "D_obs": cen, "sigma_D": sd, "z": cen / sd, "in_budgets": cen / B,
              "four_loop_D_obs": cen4, "four_loop_sigma_D": sd4, "converged": bool(ok)}
    say(f"   row {k}: M_t {c:.3f}  D_obs {cen:+.5f} +- {sd:.5f}  z {cen / sd:+.2f}  ({cen / B:+.1f} B)"
        f"  [four-loop y_t: {cen4:+.5f} +- {sd4:.5f}]" + ("" if ok else "  NOT CONVERGED"))
say(f"   reference (1307.3536 inputs): D = {-lam(*REF)[0]:+.5f}")

# forecasts: top error 0.1 GeV; alpha_s today and +-0.0001
fc = {}
for name, sas in (("alpha_s today", SAS), ("alpha_s 0.0001", 0.0001)):
    kw = dict(common, a3=AS + sas * z["as"])
    _, sd, _ = row(172.60, 172.60 + 0.1 * z["mt"], kw=kw)
    fc[name] = {"sigma_D": sd, "z_of_today_D": out["A"]["D_obs"] / sd}
    say(f"   forecast, sigma_mt 0.1 GeV, {name}: sigma_D {sd:.5f}; today's D_obs would be {out['A']['D_obs'] / sd:.1f} sigma")

zA, zA2 = out["A"]["z"], out["A'"]["z"]
if zA < 1:
    verdict = "z(A) < 1: priority to P5, P6"
elif zA < 2 or zA2 < 2:
    verdict = "1 <= z(A) < 2 (or z(A') < 2): inconclusive; P3, then P4, P9, P10 and P5, P6 in parallel"
else:
    verdict = "z(A) >= 2 and z(A') >= 2: priority to P4, P9, P10"
tension = abs(out["A"]["D_obs"] - out["B"]["D_obs"]) > out["A"]["sigma_D"]
say()
say(f"decision rule: {verdict}; rows A and B differ by more than one sigma: {tension}")
passed = all(x.passed for x in g)
say(f"all gates passed: {passed}; converged: {converged}; may be read: {passed and converged}")
(D / "output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
study.record(D, META, g, {"rows": out, "forecasts": fc, "verdict": verdict, "tension_A_B": bool(tension)},
             "cpu float64 (numpy)", passed and converged)
