"""Study P5: the seesaw window of the meter and the light-neutrino prediction of an empty desert (PLAN.md, frozen)."""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from dessert import engine, extended, lifetime, matching, study  # noqa: E402

D, META = study.open_run(__file__)
N, SEED = 20000, 11
IN = (172.60, 125.20, 0.1180, 80.3692)
B = 0.0019
# PDG 2026 summary table
DM21, S_DM21 = 7.60e-5, 0.17e-5
DM32_NO, S_DM32_NO = 2.445e-3, 0.023e-3
DM32_IO, S_DM32_IO = 2.52e-3, 0.04e-3  # |value|
S12, S_S12 = 0.307, 0.012
S13, S_S13 = 2.17e-2, 0.07e-2
lines = []


def say(s=""):
    print(s)
    lines.append(s)


def masses(m0, dm21, dm32, order):
    if order == "NO":
        m1 = m0
        m2 = np.sqrt(m1 ** 2 + dm21)
        m3 = np.sqrt(m2 ** 2 + dm32)
    else:
        m3 = m0
        m2 = np.sqrt(m3 ** 2 + dm32)
        m1 = np.sqrt(m2 ** 2 - dm21)
    return m1, m2, m3


PH = np.linspace(0, 2 * np.pi, 360, endpoint=False)
EA, EB = np.meshgrid(np.exp(1j * PH), np.exp(1j * PH), indexing="ij")


def mbb_range(m1, m2, m3, s12, s13):
    c12, c13 = 1 - s12, 1 - s13
    v = np.abs(c12 * c13 * m1 + s12 * c13 * m2 * EA + s13 * m3 * EB)
    return float(v.min()), float(v.max())


rng = np.random.default_rng(SEED)
z = rng.standard_normal((5, N))
draws = {"dm21": DM21 + S_DM21 * z[0], "s12": S12 + S_S12 * z[2], "s13": S13 + S_S13 * z[3]}
out = {}
for order, dm, sdm in (("NO", DM32_NO, S_DM32_NO), ("IO", DM32_IO, S_DM32_IO)):
    for m0 in (0.0, 1e-5):
        m1, m2, m3 = masses(m0, DM21, dm, order)
        lo, hi = mbb_range(m1, m2, m3, S12, S13)
        dd = dm + sdm * z[1]
        a, b, cc = np.broadcast_arrays(*masses(m0, draws["dm21"], dd, order))
        sums = a + b + cc
        # m_bb extremes over the phases are analytic: |x +- y +- z| combinations; use the scan on 400 draws
        idx = np.arange(400)
        r = np.array([mbb_range(a[i], b[i], cc[i], draws["s12"][i], draws["s13"][i]) for i in idx])
        key = f"{order}_m0_{m0:g}"
        out[key] = {"m": [float(m1), float(m2), float(m3)], "sum_eV": float(m1 + m2 + m3),
                    "sum_68": [float(np.percentile(sums, 16)), float(np.percentile(sums, 84))],
                    "mbb_range_eV": [lo, hi], "mbb_min_68": [float(np.percentile(r[:, 0], 16)), float(np.percentile(r[:, 0], 84))],
                    "mbb_max_68": [float(np.percentile(r[:, 1], 16)), float(np.percentile(r[:, 1], 84))]}
        say(f"   {key}: masses {m1:.3e} {m2:.4e} {m3:.4e} eV; sum {m1 + m2 + m3:.5f} eV (68%: {out[key]['sum_68'][0]:.5f}-"
            f"{out[key]['sum_68'][1]:.5f}); m_bb {lo * 1e3:.2f} to {hi * 1e3:.2f} meV")

# seesaw scale at which |D| = B
X0 = matching.start(*IN)
LSM = float(extended.run(X0, IN[0], engine.MPL, steps=2000)["x"][0, 4])
mnu = math.sqrt(DM32_NO + DM21)


def Dof(lm, ngen, steps=2000):
    M = 10.0 ** lm
    with np.errstate(all="ignore"):
        return float(extended.run(X0, IN[0], engine.MPL, steps=steps, M_N=M, yn2=extended.yn2_from_mnu(mnu * 1e9 * 1e-9, M),
                                  ngen=ngen)["x"][0, 4]) - LSM


window = {}
for ngen in (1, 3):
    lo, hi = 10.0, 15.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if abs(Dof(mid, ngen)) > B or not np.isfinite(Dof(mid, ngen)):
            hi = mid
        else:
            lo = mid
    window[ngen] = (lo + hi) / 2
    say(f"   N = {ngen}: |D| = B at log10 M_N = {window[ngen]:.3f} (m_nu = {mnu:.4f} eV); D there {Dof(window[ngen], ngen):+.5f}")
conv = abs(Dof(window[3], 3, steps=4000) - Dof(window[3], 3))

g = [study.Gate(x["name"], x["target"], x["tolerance"]) for x in META["gate"]]
g[0].check(lifetime.seesaw_bound(matching.start(173.34, 125.15, 0.1184, 80.384), 173.34, engine.MPL, 0.05, ngen=3, it=30))
g[1].check(float(masses(0.0, DM21, DM32_NO, "NO")[2] - math.sqrt(DM32_NO + DM21)))
say()
for x in g:
    say(x.line())
converged = conv < 0.01 * B
passed = all(x.passed for x in g)
say(f"convergence of D at the N = 3 window (2000 vs 4000 steps): {conv:.2e}")
say(f"all gates passed: {passed}; converged: {converged}; may be read: {passed and converged}")
(D / "output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
study.record(D, META, g, {"light": out, "seesaw_log10_MN_at_B": window, "m_nu_eV": mnu}, "cpu float64 (numpy)",
             passed and converged)
