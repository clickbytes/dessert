"""Study P17: the meter with the pole mass of 2603.28865 (PLAN.md, frozen). Run: python studies/P17-meter-c/run.py"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from dessert import critical, engine, matching, study  # noqa: E402

D, META = study.open_run(__file__)
N, SEED, B = 20000, 7, 0.0019
AS, SAS = 0.1180, 0.0009
MH, SMH = 125.20, 0.11
MW, SMW = 80.3692, 0.0133
REF = (173.34, 125.15, 0.1184, 80.384)
P7_D_A = 0.010471080754019134  # studies/P7-meter/results.json, row A


def lam(Mt, Mh, a3, MW_, dlam=0.0, dyt=0.0, steps=800, four=False):
    Mt = np.atleast_1d(np.asarray(Mt, dtype=float))
    extra = critical.dyt4(Mt, np.broadcast_to(np.asarray(a3, dtype=float), Mt.shape)) if four else 0.0
    X = matching.start(Mt, Mh, a3, MW_, dlam, dyt + extra)
    return engine.run(X, Mt, steps=steps, device="cpu")["x"][:, 4]


g = [study.Gate(x["name"], x["target"], x["tolerance"]) for x in META["gate"]]
g[0].check(lam(*REF)[0])
g[1].check((lam(REF[0] + 1, *REF[1:])[0] - lam(REF[0] - 1, *REF[1:])[0]) / 2)
g[2].check((lam(REF[0], REF[1], REF[2] + 0.0007, REF[3])[0] - lam(REF[0], REF[1], REF[2] - 0.0007, REF[3])[0]) / 2)
g[3].check((lam(REF[0], REF[1] + 1, REF[2], REF[3])[0] - lam(REF[0], REF[1] - 1, REF[2], REF[3])[0]) / 2)

rng = np.random.default_rng(SEED)
z = {k: rng.standard_normal(N) for k in ("mt", "as", "mh", "mw", "dl", "dy")}
common = dict(Mh=MH + SMH * z["mh"], a3=AS + SAS * z["as"], MW_=MW + SMW * z["mw"], dlam=matching.DLAM_TH * z["dl"],
              dyt=matching.DYT_TH * z["dy"])

sA, sC = 0.27, 0.26
mAC = (172.60 / sA ** 2 + 172.81 / sC ** 2) / (1 / sA ** 2 + 1 / sC ** 2)
sAC = 1 / math.sqrt(1 / sA ** 2 + 1 / sC ** 2)
rows = {"A": (172.60, 0.27), "C": (172.81, 0.26), "C'": (172.31, 0.25), "C''": (172.81, math.hypot(0.26, 0.43)),
        "AC": (mAC, sAC)}


def bits(d, s):
    """log2 of [flat D in (0, 0.03)] / [D = 0] for a Gaussian measurement d +- s."""
    num = 0.5 * (math.erf((0.03 - d) / (s * math.sqrt(2))) - math.erf((0 - d) / (s * math.sqrt(2)))) / 0.03
    den = math.exp(-0.5 * (d / s) ** 2) / (s * math.sqrt(2 * math.pi))
    return math.log2(num / den)


lines, out, converged = [], {}, True


def say(s=""):
    print(s)
    lines.append(s)


say("P17: the meter with the pole mass of 2603.28865; CPU float64, 800 steps (convergence against 1600)")
for k, (m, s) in rows.items():
    cen = -lam(m, MH, AS, MW)[0]
    cen2 = -lam(m, MH, AS, MW, steps=1600)[0]
    d = -lam(m + s * z["mt"], **common)
    sd = float(np.std(d))
    ok = abs(cen - cen2) < 0.01 * sd
    converged &= ok
    cen4 = -lam(m, MH, AS, MW, four=True)[0]
    out[k] = {"top_pole_GeV": m, "sigma_top_GeV": s, "D_obs": cen, "sigma_D": sd, "z": cen / sd, "in_budgets": cen / B,
              "bits_populated_vs_empty": bits(cen, sd), "four_loop_D_obs": cen4, "converged": bool(ok)}
    say(f"   row {k:4s}: M_t {m:.3f} +- {s:.3f}  D_obs {cen:+.5f} +- {sd:.5f}  z {cen / sd:+.2f}  ({cen / B:+.1f} B)  "
        f"bits {bits(cen, sd):+.2f}  [four-loop y_t: {cen4:+.5f}]" + ("" if ok else "  NOT CONVERGED"))
g[4].check(out["A"]["D_obs"] - P7_D_A)

# variant: row C with the alpha_s that 2603.28865 fits (NNLO m_tt fit), 0.1204 +- 0.0007
kw = dict(common, a3=0.1204 + 0.0007 * z["as"])
cv = -lam(172.81, MH, 0.1204, MW)[0]
sv = float(np.std(-lam(172.81 + 0.26 * z["mt"], **kw)))
out["C_alpha_s_0.1204"] = {"D_obs": cv, "sigma_D": sv, "z": cv / sv, "bits_populated_vs_empty": bits(cv, sv)}
say(f"   variant C with alpha_s 0.1204 +- 0.0007: D_obs {cv:+.5f} +- {sv:.5f}  z {cv / sv:+.2f}  bits {bits(cv, sv):+.2f}")
say()
for gg in g:
    say(gg.line())

zc, zc2, zc1 = out["C"]["z"], out["C''"]["z"], out["C'"]["z"]
if zc >= 2 and zc2 >= 2:
    verdict = "z(C) >= 2 and z(C'') >= 2: the gap does not depend on the Monte Carlo mass; H2 loses its main support"
elif zc >= 2 and zc1 < 2:
    verdict = "z(C) >= 2 but z(C') < 2: the gap depends on the cross-section theory settings"
elif zc < 2:
    verdict = "z(C) < 2: the gap is a property of the Monte Carlo mass; H2 strengthened"
else:
    verdict = "z(C) >= 2, z(C'') < 2, z(C') >= 2: the gap survives every setting but not the added spread"
if zc >= 2 and zc2 >= 2 and zc1 < 2:
    verdict += "; also: z(C') < 2"
say()
say("decision rule: " + verdict)
passed = all(x.passed for x in g)
say(f"all gates passed: {passed}; converged: {converged}; may be read: {passed and converged}")
(D / "output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
study.record(D, META, g, {"rows": out, "verdict": verdict}, "cpu float64 (numpy)", passed and converged)
