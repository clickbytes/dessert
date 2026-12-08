"""Study P12, attempt 3: P2's GAMBIT gates with lambda_GAMBIT = 2 lambda, singlet couplings at m_Z, two-loop singlet
running, minimum located by golden section (PLAN.md with amendments 1 and 2, frozen; decisions 0010 to 0012)."""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from dessert import engine, extended, matching, sm, study  # noqa: E402

D, META = study.open_run(__file__)
IN = dict(Mh=125.09, a3=0.1185, MW=80.384)
HALF = 0.5  # lambda_house = lambda_GAMBIT / 2
MZ = 91.1876


def sm_down(X, mu0, mu1, steps=400):
    """RK4 in t = ln mu^2 on sm.beta (three loops), from mu0 to mu1 (either direction)."""
    x = np.asarray(X, dtype=float).T.copy()
    t0, t1 = 2 * math.log(mu0), 2 * math.log(mu1)
    h = (t1 - t0) / steps
    for _ in range(steps):
        k1 = sm.beta(x, 3)
        k2 = sm.beta(x + h / 2 * k1, 3)
        k3 = sm.beta(x + h / 2 * k2, 3)
        k4 = sm.beta(x + h * k3, 3)
        x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return x.T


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


def singlet_min(Mt, steps, lam_hS):
    """(lambda, log10 mu) at the minimum: grid minimum of the full run, then golden section on log10 mu (amendment 2)."""
    X = sm_down(x0(Mt), Mt, MZ)

    def lam_at(lmu):
        return float(extended.run(X, MZ, 10.0 ** lmu, steps=steps, M_S=MZ, lam_hS=lam_hS, lam_s=0.0,
                                  singlet_loops=2)["x"][0, 4])

    r = extended.run(X, MZ, engine.MPL, steps=steps, M_S=MZ, lam_hS=lam_hS, lam_s=0.0, singlet_loops=2)
    c = math.log10(float(r["mu_min"][0]))
    a, b = c - 1.0, min(c + 1.0, math.log10(engine.MPL))
    gr = (math.sqrt(5) - 1) / 2
    x1, x2 = b - gr * (b - a), a + gr * (b - a)
    f1, f2 = lam_at(x1), lam_at(x2)
    for _ in range(40):
        if f1 < f2:
            b, x2, f2 = x2, x1, f1
            x1 = b - gr * (b - a)
            f1 = lam_at(x1)
        else:
            a, x1, f1 = x1, x2, f2
            x2 = a + gr * (b - a)
            f2 = lam_at(x2)
    xm = (a + b) / 2
    return lam_at(xm), xm


def values(steps):
    Mt = calibrate(steps)
    lm, lmu = singlet_min(Mt, steps, 0.5)
    return {"GAMBIT-0": Mt, "GAMBIT-lambda": lm, "GAMBIT-mu": lmu}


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
rb = extended.run(sm_down(x0(Mt), Mt, MZ), MZ, engine.MPL, steps=2000, M_S=MZ, lam_hS=6.5e-4, lam_s=0.0,
                  singlet_loops=2)
back = extended.run(sm_down(x0(Mt), Mt, MZ), MZ, Mt, steps=400)["x"][0, :5]
roundtrip = float(np.max(np.abs(back - x0(Mt)[0])))
rep = {"SM_min_scale_GeV": mu, "SM_min_scale_printed_GeV": 2.514e17,
       "bestfit_min": float(rb["lam_min"][0]), "bestfit_min_printed_halved": -0.0375935 * HALF,
       "bestfit_min_scale_GeV": float(rb["mu_min"][0]), "bestfit_min_scale_printed_GeV": 2.523e17,
       "M_t_z_against_likelihood_173.34_0.76": (Mt - 173.34) / 0.76, "roundtrip_mZ_Mt_max_abs": roundtrip}
say()
say("Reported, not gates:")
for k, x in rep.items():
    say(f"   {k}: {x:.6g}")
roundtrip_ok = roundtrip < 1e-8
say(f"round trip M_t -> m_Z -> M_t: max |diff| {roundtrip:.1e} (must be < 1e-8): {roundtrip_ok}")
converged &= roundtrip_ok
passed = all(g.passed for g in gates)
say(f"all gates passed: {passed}; converged: {converged}; may be read: {passed and converged}")
(D / "output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
study.record(D, META, gates, {"values_2000": v2, "values_4000": v4, "reported": rep}, "cpu float64 (numpy)",
             passed and converged)
