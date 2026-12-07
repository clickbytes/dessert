"""Study P10: do F1 and F2 narrow SMASH? (PLAN.md, frozen). Run: python studies/P10-pq-seesaw/run.py"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from dessert import engine, extended, matching, sm, study  # noqa: E402

D, META = study.open_run(__file__)
IN = (172.60, 125.20, 0.1180, 80.3692)
X0 = matching.start(*IN)
lines = []


def say(s=""):
    print(s)
    lines.append(s)


def beta_pl(x5):
    """beta_lambda = d lambda / d ln mu at the end state (three loops)."""
    return 2 * sm.beta(np.asarray(x5, dtype=float).T[:, :], 3)[4]


g = [study.Gate(x["name"], x["target"], x["tolerance"]) for x in META["gate"]]
g[0].check(float(engine.run(matching.start(173.34, 125.15, 0.1184, 80.384), 173.34, device="cpu")["x"][0, 4]))
g[1].check(float(np.log10(engine.run(matching.start(172.57, 125.20, 0.1180, 80.3692), 172.57, device="cpu")["mu_cross"][0])))

# instability scale, central and over the draws of P7's errors
r = engine.run(X0, IN[0], device="cpu")
LI = float(r["mu_cross"][0])
rng = np.random.default_rng(13)
n = 20000
z = rng.standard_normal((6, n))
Mt = IN[0] + 0.27 * z[0]
Xd = matching.start(Mt, IN[1] + 0.11 * z[1], IN[2] + 0.0009 * z[2], IN[3] + 0.0133 * z[3], matching.DLAM_TH * z[4],
                    matching.DYT_TH * z[5])
rd = engine.run(Xd, Mt, device="cpu")
li = np.log10(rd["mu_cross"])
stable = np.isnan(li)
q = np.nanpercentile(li, [16, 50, 84])
bsm_draws = beta_pl(rd["x"])
sig_beta = float(np.std(bsm_draws))
xs = extended.run(X0, IN[0], engine.MPL, steps=2000)["x"][0, :5]
bsm = float(beta_pl(xs[None, :])[0])
say(f"P10: Lambda_I = {LI:.3e} GeV at row A; draws: log10 16/50/84% = {q[0]:.2f}/{q[1]:.2f}/{q[2]:.2f}; stable to M_Pl in "
    f"{100 * stable.mean():.2f}% of draws")
say(f"   beta_lambda(M_Pl), SM: {bsm:+.6f}; spread over the draws sigma_beta = {sig_beta:.6f}")

LSM = float(extended.run(X0, IN[0], engine.MPL, steps=2000)["x"][0, 4])
mr = np.logspace(8, math.log10(LI), 25)
rows, moved = [], []
for m in mr:
    lo, hi = 0.0, 0.1
    for _ in range(40):
        mid = (lo + hi) / 2
        if extended.run(X0, IN[0], engine.MPL, steps=2000, M_J=m, dlam=mid)["x"][0, 4] > 0:
            hi = mid
        else:
            lo = mid
    dl = (lo + hi) / 2
    xe = extended.run(X0, IN[0], engine.MPL, steps=2000, M_J=m, dlam=dl)["x"][0, :5]
    b = float(beta_pl(xe[None, :])[0])
    rows.append({"m_rho_GeV": float(m), "delta_F1": dl, "lambda_MPl": float(xe[4]), "beta_MPl": b})
    moved.append(abs(b - bsm))
for row in rows[::4] + [rows[-1]]:
    say(f"   m_rho {row['m_rho_GeV']:.2e}: delta for F1 = {row['delta_F1']:.5f}; beta(M_Pl) = {row['beta_MPl']:+.6f}")
f2_not_condition = max(moved) < sig_beta
say(f"   largest change of beta(M_Pl) by the F1 jump: {max(moved):.2e} (sigma_beta {sig_beta:.2e})")
verdict = ("negative: F2 is not a condition on SMASH; F1 fixes delta(m_rho); v_sigma stays free" if f2_not_condition
           else "the jump moves beta(M_Pl) by more than sigma_beta: see the F1+F2 rows")
conv = abs(float(extended.run(X0, IN[0], engine.MPL, steps=4000, M_J=mr[12], dlam=rows[12]["delta_F1"])["x"][0, 4])
           - rows[12]["lambda_MPl"])
say()
for x in g:
    say(x.line())
say(f"decision: {verdict}; window top = Lambda_I (the SM instability scale, an input)")
converged = conv < 1e-5
passed = all(x.passed for x in g)
say(f"convergence (2000 vs 4000 steps at the middle point): {conv:.1e}; all gates passed: {passed}; may be read: {passed and converged}")
(D / "output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
study.record(D, META, g, {"Lambda_I_GeV": LI, "log10_Lambda_I_16_50_84": [float(v) for v in q],
                          "stable_fraction": float(stable.mean()), "beta_SM_MPl": bsm, "sigma_beta": sig_beta,
                          "F1_rows": rows, "verdict": verdict}, "cpu float64 (numpy)", passed and converged)
