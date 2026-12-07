"""Study P6: the Planck end and the Higgs-inflation jump (PLAN.md, frozen). Run: python studies/P6-inflation-planck/run.py"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from dessert import engine, extended, matching, study  # noqa: E402

D, META = study.open_run(__file__)
B = 0.0019
MH, AS, MW = 125.20, 0.1180, 80.3692
A_IN = (172.60, MH, AS, MW)
MP_RED = 2.435e18
lines = []


def say(s=""):
    print(s)
    lines.append(s)


def lam_end(Mt, mu1, Mh=MH, a3=AS, mw=MW, steps=800):
    return float(engine.run(matching.start(Mt, Mh, a3, mw), Mt, mu1=mu1, steps=steps, device="cpu")["x"][0, 4])


def crit(mu1, steps=800):
    lo, hi = 165.0, 180.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if lam_end(mid, mu1, steps=steps) > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


g = [study.Gate(x["name"], x["target"], x["tolerance"]) for x in META["gate"]]
g[0].check(lam_end(173.34, engine.MPL, 125.15, 0.1184, 80.384))
c19, c18g = crit(engine.MPL), crit(2.44e18)
g[1].check(c18g - c19)
c18 = crit(MP_RED)
slope = (lam_end(173.60, engine.MPL) - lam_end(171.60, engine.MPL)) / 2
shift_B = abs(c18 - c19) * abs(slope) / B
d19, d18 = -lam_end(172.60, engine.MPL), -lam_end(172.60, MP_RED)
conv = abs(crit(engine.MPL, steps=1600) - c19)
say(f"P6: critical top pole mass {c19:.3f} GeV at 1.22e19, {c18:.3f} at 2.435e18 (shift {c18 - c19:+.3f} GeV = {shift_B:.2f} B)")
say(f"   D_obs (row A inputs): {d19:+.5f} at 1.22e19, {d18:+.5f} at 2.435e18")
say(f"   slope d lambda / d M_t at M_Pl: {slope:.5f} per GeV; convergence of the critical mass (800 vs 1600 steps): {conv:.1e} GeV")

X0 = matching.start(*A_IN)
LSM = float(extended.run(X0, A_IN[0], engine.MPL, steps=2000)["x"][0, 4])
jumps = {}
for xi in (15, 1500):
    MJ = MP_RED / xi
    for dl in (0.008, 0.0133, 0.015, 0.029):
        for sign in (+1, -1):
            v = float(extended.run(X0, A_IN[0], engine.MPL, steps=2000, M_J=MJ, dlam=sign * dl)["x"][0, 4]) - LSM
            jumps[f"xi{xi}_dl{sign * dl:+g}"] = v
            say(f"   xi {xi:5d} (M_J {MJ:.2e} GeV), jump {sign * dl:+.4f}: D = {v:+.5f} = {v / B:+.1f} B")
for x in g:
    say(x.line())
harmless = shift_B < 0.25
all_above = all(abs(v) > B for v in jumps.values())
say(f"Planck end harmless (shift < 0.25 B): {harmless}; every printed jump above B: {all_above}")
converged = conv < 0.01
passed = all(x.passed for x in g)
say(f"all gates passed: {passed}; converged: {converged}; may be read: {passed and converged}")
(D / "output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
study.record(D, META, g, {"crit_1.22e19": c19, "crit_2.435e18": c18, "crit_2.44e18": c18g, "shift_in_B": shift_B,
                          "D_obs_1.22e19": d19, "D_obs_2.435e18": d18, "jumps_D": jumps, "harmless_end": harmless,
                          "all_jumps_above_B": all_above}, "cpu float64 (numpy)", passed and converged)
