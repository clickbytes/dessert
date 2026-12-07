"""Study P2: the nine gates of PLAN.md (frozen). Run: python studies/P2-instrument/run.py

Every gate value is computed at 2000 and at 4000 RK4 steps; if any moves by more than 1 % of its tolerance the run is
marked as not to be read (PLAN.md section 2).
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from dessert import engine, extended, lifetime, matching, study  # noqa: E402

D, META = study.open_run(__file__)

# 1407.6015 table 1: couplings at M_t = 173.1 GeV (g1 there is g')
KR_X0 = np.array([[5 / 3 * 0.358725 ** 2, 0.648184 ** 2, 1.16449 ** 2, 0.935644 ** 2, 0.126971]])
KR_MU0, KR_MU1 = 173.1, 1.2e19
GAMBIT_IN = dict(Mh=125.09, a3=0.1185, MW=80.384)
SEESAW_IN = (173.34, 125.15, 0.1184, 80.384)


def gambit_x0(Mt):
    return matching.start(Mt, GAMBIT_IN["Mh"], GAMBIT_IN["a3"], GAMBIT_IN["MW"])


def sm_min(Mt, steps):
    r = extended.run(gambit_x0(Mt), Mt, engine.MPL, steps=steps)
    return float(r["lam_min"][0]), float(r["mu_min"][0])


def calibrate(steps, target=-0.037631, lo=165.0, hi=185.0, it=50):
    """The M_t at which the Standard Model's smallest lambda equals GAMBIT's (a larger M_t gives a lower minimum)."""
    flo, fhi = sm_min(lo, steps)[0] - target, sm_min(hi, steps)[0] - target
    if not (flo > 0 > fhi):
        return float("nan")
    for _ in range(it):
        mid = (lo + hi) / 2
        if sm_min(mid, steps)[0] - target > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def values(steps):
    v = {}
    r = extended.run(KR_X0, KR_MU0, KR_MU1, steps=steps)
    v["KR-0"] = float(r["x"][0, 4])
    r = extended.run(KR_X0, KR_MU0, KR_MU1, steps=steps, M_S=795.0, lam_hS=0.239, lam_s=0.389 / 6)
    v["KR-a"] = float(r["x"][0, 4])
    r = extended.run(KR_X0, KR_MU0, KR_MU1, steps=steps, M_S=620.0, lam_hS=0.185, lam_s=1.0 / 6)
    v["KR-b"], v["KR-c"], v["KR-d"] = float(r["x"][0, 4]), float(r["x"][0, 5]), float(6 * r["x"][0, 6])
    Mt = calibrate(steps)
    v["GAMBIT-0"] = Mt
    if math.isnan(Mt):
        v["GAMBIT-lambda"] = v["GAMBIT-mu"] = float("nan")
    else:
        r = extended.run(gambit_x0(Mt), Mt, engine.MPL, steps=steps, M_S=Mt, lam_hS=0.5, lam_s=0.0)
        v["GAMBIT-lambda"], v["GAMBIT-mu"] = float(r["lam_min"][0]), float(np.log10(r["mu_min"][0]))
    x0 = matching.start(*SEESAW_IN)
    v["seesaw"] = lifetime.seesaw_bound(x0, SEESAW_IN[0], engine.MPL, m_nu_eV=0.05, ngen=3, steps=steps)
    return v


def info(steps, Mt):
    out = {"seesaw_log10_MN_one_generation": lifetime.seesaw_bound(matching.start(*SEESAW_IN), SEESAW_IN[0], engine.MPL,
                                                                  m_nu_eV=0.05, ngen=1, steps=steps)}
    if not math.isnan(Mt):
        lm, mu = sm_min(Mt, steps)
        out["gambit_SM_min_scale_GeV"] = mu
        out["gambit_SM_min_scale_printed_GeV"] = 2.514e17
        r = extended.run(gambit_x0(Mt), Mt, engine.MPL, steps=steps, M_S=Mt, lam_hS=6.5e-4, lam_s=0.0)
        out["gambit_bestfit_min"] = float(r["lam_min"][0])
        out["gambit_bestfit_min_scale_GeV"] = float(r["mu_min"][0])
        out["gambit_bestfit_printed"] = [-0.0375935, 2.523e17]
    return out


GATES = [  # name in study.toml order, target, tolerance (PLAN.md section 4)
    ("KR-0", -0.0123196, 0.0001), ("KR-a", 0.0, 0.0005), ("KR-b", -0.0029, 0.0005), ("KR-c", 0.424, 0.005),
    ("KR-d", 4.66, 0.1), ("GAMBIT-0", 173.34, 6.84), ("GAMBIT-lambda", 0.0522133, 0.005), ("GAMBIT-mu", 9.146, 0.3),
    ("seesaw", 14.0, 0.48),
]

lines = []


def say(s=""):
    print(s)
    lines.append(s)


v2, v4 = values(2000), values(4000)
say("P2: nine gates (PLAN.md section 4), CPU float64, 2000 steps; convergence against 4000 steps")
gates, converged = [], True
for (name, target, tol), g in zip(GATES, META["gate"]):
    gate = study.Gate(g["name"], target, tol)
    gate.check(v2[name])
    gates.append(gate)
    a, b = v2[name], v4[name]
    ok = (math.isnan(a) and math.isnan(b)) or abs(a - b) <= 0.01 * tol
    converged &= ok
    say(gate.line() + ("" if ok else f"   [NOT CONVERGED: 4000 steps gives {b:.6g}]"))
extra = info(2000, v2["GAMBIT-0"])
say()
say("Reported, not gates:")
for k, x in extra.items():
    say(f"   {k}: {x}")
passed = all(g.passed for g in gates) and converged
say()
say(f"all gates passed: {all(g.passed for g in gates)}; converged: {converged}; may be read: {passed}")
(D / "output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
study.record(D, META, gates, {"values_2000": v2, "values_4000": v4, "reported": extra}, "cpu float64 (numpy)", passed)
