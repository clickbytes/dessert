"""Study P12: P2's GAMBIT gates with lambda_GAMBIT = 2 lambda (PLAN.md, frozen; decision 0010)."""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from dessert import engine, extended, matching, study  # noqa: E402

D, META = study.open_run(__file__)
IN = dict(Mh=125.09, a3=0.1185, MW=80.384)
HALF = 0.5  # lambda_house = lambda_GAMBIT / 2


def x0(Mt):
    return matching.start(Mt, IN["Mh"], IN["a3"], IN["MW"])


def sm_min(Mt, steps):
    r = extended.run(x0(Mt), Mt, engine.MPL, steps=steps)
    return float(r["lam_min"][0]), float(r["mu_min"][0])


def calibrate(steps, target=-0.037631 * HALF, lo=165.0, hi=185.0, it=50):
    flo, fhi = sm_min(lo, steps)[0] - target, sm_min(hi, steps)[0] - target
    if not (flo > 0 > fhi):
        return float("nan")
    for _ in range(it):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if sm_min(mid, steps)[0] - target > 0 else (lo, mid)
    return (lo + hi) / 2


def values(steps):
    Mt = calibrate(steps)
    r = extended.run(x0(Mt), Mt, engine.MPL, steps=steps, M_S=Mt, lam_hS=0.5, lam_s=0.0)
    return {"GAMBIT-0": Mt, "GAMBIT-lambda": float(r["lam_min"][0]), "GAMBIT-mu": float(np.log10(r["mu_min"][0]))}


lines = []


def say(s=""):
    print(s)
    lines.append(s)


v2, v4 = values(2000), values(4000)
gates, converged = [], True
for key, g in zip(("GAMBIT-0", "GAMBIT-lambda", "GAMBIT-mu"), META["gate"]):
    gate = study.Gate(g["name"], g["target"], g["tolerance"])
    gate.check(v2[key])
    gates.append(gate)
    ok = abs(v2[key] - v4[key]) <= 0.01 * float(g["tolerance"])
    converged &= ok
    say(gate.line() + ("" if ok else f"   [NOT CONVERGED: 4000 steps gives {v4[key]:.6g}]"))
Mt = v2["GAMBIT-0"]
lm, mu = sm_min(Mt, 2000)
rb = extended.run(x0(Mt), Mt, engine.MPL, steps=2000, M_S=Mt, lam_hS=6.5e-4, lam_s=0.0)
rep = {"SM_min_scale_GeV": mu, "SM_min_scale_printed_GeV": 2.514e17,
       "bestfit_min": float(rb["lam_min"][0]), "bestfit_min_printed_halved": -0.0375935 * HALF,
       "bestfit_min_scale_GeV": float(rb["mu_min"][0]), "bestfit_min_scale_printed_GeV": 2.523e17,
       "M_t_z_against_likelihood_173.34_0.76": (Mt - 173.34) / 0.76}
say()
say("Reported, not gates:")
for k, x in rep.items():
    say(f"   {k}: {x:.6g}")
passed = all(g.passed for g in gates)
say(f"all gates passed: {passed}; converged: {converged}; may be read: {passed and converged}")
(D / "output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
study.record(D, META, gates, {"values_2000": v2, "values_4000": v4, "reported": rep}, "cpu float64 (numpy)",
             passed and converged)
