"""Study P9: one resident; the Z2 point and F2 for the singlet with a vacuum value (PLAN.md, frozen)."""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
from scipy import constants as c

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from dessert import conventions, engine, extended, matching, sm, study  # noqa: E402

D, META = study.open_run(__file__)
IN = (172.60, 125.20, 0.1180, 80.3692)
X0 = matching.start(*IN)
DOBS, SD = 0.0105, 0.0030
LS, FN, MN, MH = 0.1, 0.30, 0.93895, 125.20
GEV2_TO_CM2 = (c.hbar * c.c / c.e * 1e-9 * 1e2) ** 2
lines = []


def say(s=""):
    print(s)
    lines.append(s)


def run(n, **kw):
    with np.errstate(all="ignore"):
        return extended.run(np.repeat(X0, n, 0), IN[0], engine.MPL, steps=2000, **kw)


LSM = float(run(1)["x"][0, 4])


def bisect(f, lo, hi, n, it=40):
    lo, hi = np.full(n, lo, float), np.full(n, hi, float)
    for _ in range(it):
        mid = (lo + hi) / 2
        above = f(mid)
        hi, lo = np.where(above, mid, hi), np.where(above, lo, mid)
    return (lo + hi) / 2


def lam_rel(m):
    return 10 ** (-3.63 + 1.04 * np.log10(m))


def sigma_si(lam, m):
    mu = MN * m / (MN + m)
    return lam ** 2 * FN ** 2 / (4 * math.pi) * mu ** 2 * MN ** 2 / (MH ** 4 * m ** 2) * GEV2_TO_CM2


g = [study.Gate(x["name"], x["target"], x["tolerance"]) for x in META["gate"]]
KR = np.array([[5 / 3 * 0.358725 ** 2, 0.648184 ** 2, 1.16449 ** 2, 0.935644 ** 2, 0.126971]])
g[0].check(float(extended.run(KR, 173.1, 1.2e19, steps=2000, M_S=795.0, lam_hS=0.239, lam_s=0.389 / 6)["x"][0, 4]))
g[1].check(float(lam_rel(795.0)))

# A: the Z2 point
m = np.logspace(math.log10(70), math.log10(5000), 80)
A = {}
for key, target in (("central", DOBS), ("minus", DOBS - SD), ("plus", DOBS + SD)):
    lf = bisect(lambda lam: ~(run(len(m), M_S=m, lam_hS=lam, lam_s=LS)["x"][:, 4] - LSM <= target), 0.0, 1.5, len(m))
    diff = np.log(lf) - np.log(lam_rel(m))
    k = np.where(np.sign(diff[:-1]) != np.sign(diff[1:]))[0]
    if len(k):
        j = k[0]
        x0, x1 = np.log(m[j]), np.log(m[j + 1])
        ms = float(np.exp(x0 - diff[j] * (x1 - x0) / (diff[j + 1] - diff[j])))
        ls = float(lam_rel(ms))
        s = float(sigma_si(ls, ms))
        R = s / (2.2e-48 * ms / 40.0)
        A[key] = {"m_star_GeV": ms, "lam_star": ls, "sigma_SI_cm2": s, "R": R}
        say(f"   A [{key}]: m* = {ms:.0f} GeV, lam* = {ls:.4f}, sigma_SI = {s:.3e} cm2, R = {R:.1f}")
    else:
        A[key] = None
        say(f"   A [{key}]: no crossing on [70, 5000] GeV")

# B: F2 for the singlet with a vacuum value
MS = np.logspace(3, 16, 15)


def lam_F1(lam):
    return (run(len(MS), M_S=MS, lam_hS=lam, lam_s=LS, M_J=MS, dlam=conventions.threshold(lam, LS))["x"][:, 4] <= 0) == False  # NaN counts as above


lh = bisect(lam_F1, 0.0, 0.5, len(MS))
xe = run(len(MS), M_S=MS, lam_hS=lh, lam_s=LS, M_J=MS, dlam=conventions.threshold(lh, LS))["x"]
beta = 2 * sm.beta(xe[:, :5].T, 3)[4]
xs = run(1)["x"][0, :5]
bsm = float(2 * sm.beta(xs[:, None], 3)[4][0])
rng = np.random.default_rng(17)
nz = 20000
z = rng.standard_normal((6, nz))
Mt = IN[0] + 0.27 * z[0]
Xd = matching.start(Mt, IN[1] + 0.11 * z[1], IN[2] + 0.0009 * z[2], IN[3] + 0.0133 * z[3], matching.DLAM_TH * z[4],
                    matching.DYT_TH * z[5])
rd = engine.run(Xd, Mt, device="cpu")
sig_beta = float(np.std(2 * sm.beta(rd["x"].T, 3)[4]))
for i in range(0, 15, 2):
    say(f"   B: M_S {MS[i]:.1e}: lam_hS for F1 = {lh[i]:.4f} (lambda(M_Pl) {xe[i, 4]:+.1e}); beta(M_Pl) = {beta[i]:+.6f}")
say(f"   B: beta_SM(M_Pl) = {bsm:+.6f}; sigma_beta = {sig_beta:.6f}; largest |beta - beta_SM| = {np.max(np.abs(beta - bsm)):.2e}")
f2_not = bool(np.max(np.abs(beta - bsm)) < sig_beta)
Rs = [v["R"] for v in A.values() if v]
z2_excluded = bool(Rs) and min(Rs) > 1 and all(v is not None for v in A.values())
verdict = []
verdict.append(f"A: Z2 point excluded by at least R = {min(Rs):.1f}" if z2_excluded else "A: not excluded at every end (see rows)")
verdict.append("B: F2 is not a condition on the singlet with a vacuum value" if f2_not else "B: the resident moves beta(M_Pl) beyond sigma_beta")
say()
for x in g:
    say(x.line())
say("decision: " + "; ".join(verdict))
conv = abs(float(extended.run(X0, IN[0], engine.MPL, steps=4000, M_S=MS[7], lam_hS=lh[7], lam_s=LS, M_J=MS[7],
                                 dlam=conventions.threshold(lh[7], LS))["x"][0, 4]) - xe[7, 4])
passed = all(x.passed for x in g)
converged = conv < 1e-5
say(f"convergence {conv:.1e}; all gates passed: {passed}; may be read: {passed and converged}")
(D / "output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
study.record(D, META, g, {"A_Z2_point": A, "B_M_S": MS.tolist(), "B_lam_hS_F1": lh.tolist(), "B_beta": beta.tolist(),
                          "beta_SM": bsm, "sigma_beta": sig_beta, "z2_excluded": z2_excluded, "F2_not_condition": f2_not,
                          "verdict": verdict}, "cpu float64 (numpy)", passed and converged)
