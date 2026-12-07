"""Study P4: the thermal Z2 singlet that fills the meter, against the relic density and LZ (PLAN.md, frozen)."""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
from scipy import constants as c

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from dessert import engine, extended, matching, study  # noqa: E402

D, META = study.open_run(__file__)
IN = (172.60, 125.20, 0.1180, 80.3692)
X0 = matching.start(*IN)
DOBS, SD = 0.0105, 0.0030
LS, FN, MN, MH = 0.1, 0.30, 0.93895, 125.20
GEV2_TO_CM2 = (c.hbar * c.c / c.e * 1e-9 * 1e2) ** 2  # (hbar c in GeV cm)^2
LZ_MIN, LZ_M = 2.2e-48, 40.0
lines = []


def say(s=""):
    print(s)
    lines.append(s)


def lam_mpl(m, lam_hS, steps=2000):
    m, lam_hS = np.broadcast_arrays(np.atleast_1d(m).astype(float), np.atleast_1d(lam_hS).astype(float))
    with np.errstate(all="ignore"):
        return extended.run(np.repeat(X0, len(m), 0), IN[0], engine.MPL, steps=steps, M_S=m, lam_hS=lam_hS, lam_s=LS)["x"][:, 4]


LSM = float(lam_mpl([1e30], [0.0])[0])


def fill(m, target, steps=2000):
    lo, hi = np.zeros_like(m), np.full_like(m, 1.5)
    for _ in range(40):
        mid = (lo + hi) / 2
        above = ~(lam_mpl(m, mid, steps) - LSM <= target)  # a non-perturbative (NaN) point counts as above
        hi, lo = np.where(above, mid, hi), np.where(above, lo, mid)
    return (lo + hi) / 2


def lam_rel(m):
    return 10 ** (-3.63 + 1.04 * np.log10(m))


def sigma_si(lam, m):
    mu = MN * m / (MN + m)
    return lam ** 2 * FN ** 2 / (4 * math.pi) * mu ** 2 * MN ** 2 / (MH ** 4 * m ** 2) * GEV2_TO_CM2


def sigma_lim(m):
    return LZ_MIN * m / LZ_M


g = [study.Gate(x["name"], x["target"], x["tolerance"]) for x in META["gate"]]
g[0].check(float(lam_rel(795.0)))
KR = np.array([[5 / 3 * 0.358725 ** 2, 0.648184 ** 2, 1.16449 ** 2, 0.935644 ** 2, 0.126971]])
g[1].check(float(extended.run(KR, 173.1, 1.2e19, steps=2000, M_S=795.0, lam_hS=0.239, lam_s=0.389 / 6)["x"][0, 4]))

m = np.logspace(math.log10(70), math.log10(5000), 60)
res = {}
for key, target in (("central", DOBS), ("minus", DOBS - SD), ("plus", DOBS + SD)):
    lf = fill(m, target)
    lr = lam_rel(m)
    over = lf < lr
    seff = np.where(over, np.nan, sigma_si(lr, m))  # f_rel sigma_SI(lam_fill) = sigma_SI(lam_rel)
    R = seff / sigma_lim(m)
    res[key] = {"lam_fill": lf, "lam_rel": lr, "overcloses": over, "R": R}
conv = float(np.max(np.abs(fill(m[::10], DOBS, steps=4000) - res["central"]["lam_fill"][::10])))
i795 = None
lf795 = float(fill(np.array([795.0]), DOBS)[0])
R795 = float(sigma_si(max(lf795, lam_rel(795.0)), 795.0) * (lam_rel(795.0) / max(lf795, lam_rel(795.0))) ** 2 / sigma_lim(795.0))

say(f"P4: lambda_SM(M_Pl) = {LSM:.6f}; lam_fill convergence (2000 vs 4000 steps) max |diff| = {conv:.2e}")
for x in g:
    say(x.line())
say()
say("   m_S (GeV)  lam_fill  lam_rel  overcloses  sigma_SI(lam_rel) cm2  bound cm2  R")
for j in range(0, 60, 6):
    r = res["central"]
    say(f"   {m[j]:9.1f}  {r['lam_fill'][j]:.4f}  {r['lam_rel'][j]:.4f}  {bool(r['overcloses'][j])!s:5}  "
        f"{sigma_si(r['lam_rel'][j], m[j]):.3e}  {sigma_lim(m[j]):.3e}  {r['R'][j]:.3g}")
summary = {}
for key, r in res.items():
    ok = ~np.isnan(r["R"])
    summary[key] = {"min_R": float(np.nanmin(r["R"])) if ok.any() else None,
                    "m_at_min_R": float(m[ok][np.nanargmin(r["R"][ok])]) if ok.any() else None,
                    "masses_overclosing_GeV": [float(x) for x in m[r["overcloses"]]]}
    say(f"   [{key}] min R = {summary[key]['min_R']}, at m_S = {summary[key]['m_at_min_R']}; overclosing masses: "
        f"{len(summary[key]['masses_overclosing_GeV'])} of 60")
say(f"   at 795 GeV: lam_fill = {lf795:.4f}, lam_rel = {float(lam_rel(795.0)):.4f}, R = {R795:.3g}")
minR = summary["central"]["min_R"]
verdict = (f"negative: excluded by at least a factor {minR:.3g}" if minR is not None and minR > 1
           else "a window with R <= 1 exists under the conservative bound: not claimed allowed")
say(f"decision rule: {verdict}")
converged = conv < 1e-3
passed = all(x.passed for x in g)
say(f"all gates passed: {passed}; converged: {converged}; may be read: {passed and converged}")
(D / "output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
study.record(D, META, g, {"lambda_SM_MPl": LSM, "summary": summary, "R_795": R795, "lam_fill_795": lf795,
                          "verdict": verdict, "convergence_max_diff": conv}, "cpu float64 (numpy)", passed and converged)
