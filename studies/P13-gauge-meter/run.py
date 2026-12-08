"""Study P13: the top mass of asymptotically safe gravity as a second meter (PLAN.md, frozen).

Run: python studies/P13-gauge-meter/run.py
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from dessert import engine, matching, study  # noqa: E402

K = 1 / (16 * math.pi ** 2)
MTR = 1e19
MH, SMH, AS, SAS, MW, SMW = 125.20, 0.11, 0.1180, 0.0009, 80.3692, 0.0133
YQ, YT, YB = 1 / 6, 2 / 3, -1 / 3
B0Y = (19 + 36 * (YB ** 2 + 2 * YQ ** 2 + YT ** 2)) / 6       # 41/6, g_Y = g'
B2, B3 = -19 / 6, -7.0
FG_P, FY_P = 9.7e-3, 1.188e-4                                  # the paper's set-up (Fig. 1)
EFOLDS = 1000.0


def beta(s, bY, b2, b3, fg, fy):
    gY, g2, g3, yt, yb = s
    gyuk = 9 / 4 * g2 ** 2 + 8 * g3 ** 2
    return np.array([
        bY * K * gY ** 3 - fg * gY, b2 * K * g2 ** 3 - fg * g2, b3 * K * g3 ** 3 - fg * g3,
        yt * K * (1.5 * yb ** 2 + 4.5 * yt ** 2 - gyuk) - fy * yt - 3 * yt * K * (YQ ** 2 + YT ** 2) * gY ** 2,
        yb * K * (1.5 * yt ** 2 + 4.5 * yb ** 2 - gyuk) - fy * yb - 3 * yb * K * (YQ ** 2 + YB ** 2) * gY ** 2])


def rk4(s, t0, t1, n, hold_gY=None, **c):
    s, h = np.array(s, dtype=float), (t1 - t0) / n
    for _ in range(n):
        k1 = beta(s, **c); k2 = beta(s + h / 2 * k1, **c); k3 = beta(s + h / 2 * k2, **c); k4 = beta(s + h * k3, **c)
        s = s + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if hold_gY is not None:
            s[0] = s[0] * 0 + hold_gY
    return s


def fixed_point(fg, fy, bY):
    gY2 = 16 * math.pi ** 2 * fg / bY
    yt2 = 8 / 3 * math.pi ** 2 * (fy + 3 * fg * (2 * YQ ** 2 + 3 * YT ** 2 - YB ** 2) / (2 * bY))
    yb2 = 8 / 3 * math.pi ** 2 * (fy + 3 * fg * (2 * YQ ** 2 + 3 * YB ** 2 - YT ** 2) / (2 * bY))
    return gY2, yt2, yb2


def fy_from_s(s, fg, bY):
    return 3 * s / (8 * math.pi ** 2) - 3 * fg * (2 * YQ ** 2 + 3 * YB ** 2 - YT ** 2) / (2 * bY)


def critical(gY, g2, g3, s, db=(0.0, 0.0, 0.0), n=5000):
    """y_t(M_tr) on the critical trajectory; gY, g2, g3 at M_tr (arrays); s = y_b*^2."""
    bY, b2, b3 = B0Y + 5 / 3 * db[0], B2 + db[1], B3 + db[2]
    fg = bY * gY ** 2 / (16 * math.pi ** 2)
    fy = fy_from_s(s, fg, bY)
    _, yt2, yb2 = fixed_point(fg, fy, bY)
    z = np.zeros_like(gY)
    c = dict(bY=bY, b2=b2, b3=b3, fg=fg, fy=fy)
    up = rk4([gY, g2, g3, z, z], 0.0, EFOLDS, n, hold_gY=gY, **c)
    dn = rk4([gY, up[1], up[2], np.sqrt(yt2), np.sqrt(np.maximum(yb2, 0.0))], EFOLDS, 0.0, n, hold_gY=gY, **c)
    return dn[3]


def below(Mt, mtr, Mh, a3, MW_, dyt, steps=800):
    Mt = np.atleast_1d(np.asarray(Mt, dtype=float))
    x = engine.run(matching.start(Mt, Mh, a3, MW_, 0.0, dyt), Mt, mu1=mtr, steps=steps, device="cpu")["x"]
    return x


def resident_shift(Mt, M, mtr, db, Mh, a3, MW_, dyt):
    """One-loop shifts at M_tr from a resident above M: d(1/g_i^2) and d ln y_t."""
    xM = below(Mt, M, Mh, a3, MW_, dyt)
    L = math.log(mtr / M)
    t = np.linspace(0.0, L, 2001)
    b = np.array([41 / 10, -19 / 6, -7.0])
    dl = np.zeros(len(xM))
    for i, cy in enumerate((17 / 20, 9 / 4, 8.0)):
        inv0 = 1 / xM[:, i][:, None] - 2 * b[i] * K * t[None, :]
        inv1 = inv0 - 2 * db[i] * K * t[None, :]
        dl += -cy * K * np.trapezoid(1 / inv1 - 1 / inv0, t, axis=1)
    dinv = -2 * np.array(db) * K * L
    return dinv, dl


def mt_as(mtr=MTR, s=None, Mh=MH, a3=AS, MW_=MW, dyt=0.0, db=(0.0, 0.0, 0.0), M=None, n=5000, steps=800):
    s = S0 if s is None else s
    nn = max(np.size(Mh), np.size(a3), np.size(MW_), np.size(dyt))

    def F(Mt):
        x = below(Mt, mtr, Mh, a3, MW_, dyt, steps)
        g1sq, g2sq, g3sq, yt = x[:, 0], x[:, 1], x[:, 2], np.sqrt(x[:, 3])
        if M is not None:
            dinv, dl = resident_shift(Mt, M, mtr, db, Mh, a3, MW_, dyt)
            g1sq, g2sq, g3sq = 1 / (1 / g1sq + dinv[0]), 1 / (1 / g2sq + dinv[1]), 1 / (1 / g3sq + dinv[2])
            yt = yt * np.exp(dl)
        return yt - critical(np.sqrt(0.6 * g1sq), np.sqrt(g2sq), np.sqrt(g3sq), s, db, n)

    a, b = np.full(nn, 172.6), np.full(nn, 180.0)
    fa, fb = F(a), F(b)
    for _ in range(12):
        c = b - fb * (b - a) / (fb - fa)
        a, fa, b, fb = b, fb, c, F(c)
        if np.max(np.abs(b - a)) < 0.001:
            break
    return b


def main():
    global S0
    d, meta = study.open_run(__file__)
    lines = []

    def say(t=""):
        print(t, flush=True)
        lines.append(t)

    g = [study.Gate(x["name"], x["target"], x["tolerance"]) for x in meta["gate"]]
    # gates: the paper's one-loop set-up
    gY2, yt2, yb2 = fixed_point(FG_P, FY_P, B0Y)
    S0 = yb2
    x0 = matching.start(172.60, MH, AS, MW)[0]
    sm = dict(bY=B0Y, b2=B2, b3=B3, fg=0.0, fy=0.0)
    up = rk4([0.0, math.sqrt(x0[1]), math.sqrt(x0[2]), 0.0, 0.0], math.log(172.60), math.log(MTR), 4000, **sm)
    c = dict(bY=B0Y, b2=B2, b3=B3, fg=FG_P, fy=FY_P)
    gYs = math.sqrt(gY2)
    uv = rk4([gYs, up[1], up[2], 0.0, 0.0], 0.0, EFOLDS, 5000, hold_gY=gYs, **c)
    dn = rk4([gYs, uv[1], uv[2], math.sqrt(yt2), math.sqrt(max(yb2, 0.0))], EFOLDS, 0.0, 5000, hold_gY=gYs, **c)
    ir = rk4(dn, math.log(MTR), math.log(173.0), 4000, **sm)
    g[0].check(ir[0])
    g[1].check(ir[3])
    say("P13: the top mass of asymptotically safe gravity (1803.04027, critical trajectory) as a second meter; CPU float64")
    for gg in g:
        say(gg.line())
    say(f"   reported: y_t(M_tr) critical {dn[3]:.4f}, y_b(M_tr) {dn[4]:.5f}, y_b(173 GeV) {ir[4]:.4f}; s0 = y_b*^2 = {S0:.3e}")
    say()

    out = {"s0": S0}
    cen = float(mt_as()[0])
    cen2 = float(mt_as(n=10000, steps=1600)[0])
    converged = abs(cen - cen2) < 0.02
    say(f"M_t^AS (central inputs, M_tr 1e19 GeV, s = s0): {cen:.3f} GeV; doubled steps {cen2:.3f}; converged {converged}")
    sv = {}
    for k, s in (("0", 0.0), ("4s0", 4 * S0)):
        sv[k] = float(mt_as(s=s)[0])
        say(f"   s = {k}: {sv[k]:.3f} GeV")
    ss = max(abs(v - cen) for v in sv.values())
    for mu in (1.22e19, 2.435e18):
        v = float(mt_as(mtr=mu)[0])
        out[f"transition_{mu:.4g}"] = v
        say(f"   transition at {mu:.4g} GeV: {v:.3f} GeV")
    rng = np.random.default_rng(13)
    nd = 500
    dr = dict(Mh=MH + SMH * rng.standard_normal(nd), a3=AS + SAS * rng.standard_normal(nd),
              MW_=MW + SMW * rng.standard_normal(nd), dyt=matching.DYT_TH * rng.standard_normal(nd))
    draws = mt_as(**dr)
    sp = float(np.std(draws))
    say(f"   inputs (500 draws): sigma {sp:.3f} GeV; s systematic {ss:.3f} GeV")
    out.update({"Mt_AS": cen, "Mt_AS_doubled": cen2, "s_variants": sv, "sigma_inputs": sp, "sigma_s": ss})
    for lab, (m, e) in (("A", (172.60, 0.27)), ("C", (172.81, 0.26))):
        st = math.sqrt(e ** 2 + sp ** 2 + ss ** 2)
        out[f"pull_{lab}"] = (cen - m) / st
        say(f"   against row {lab} ({m} +- {e}): {cen - m:+.3f} GeV = {(cen - m) / st:+.2f} sigma_tot")
    say("   FOUNDATION (lambda(M_Pl) = 0, P6): 170.972 GeV")
    say()

    res = {"Xi1 (1,3)_1": (3 / 5, 2 / 3, 0.0), "S1 (1,1)_1": (1 / 5, 0.0, 0.0), "Xi (1,3)_0": (0.0, 1 / 3, 0.0),
           "SMASH quark (3,1)_-1/3": (4 / 15, 0.0, 2 / 3), "singlet S (control)": (0.0, 0.0, 0.0)}
    out["residents"] = {}
    say("residents: shift of M_t^AS (one-loop Delta b above M and above M_tr)")
    for name, db in res.items():
        row = {f"{M:.0e}": float(mt_as(db=db, M=M)[0]) - cen for M in (1e3, 1e6, 1e10)}
        seen = max(abs(v) for v in row.values()) > 0.5
        out["residents"][name] = {"delta_b": db, "shift_GeV": row, "seen": seen}
        say(f"   {name:24s} " + "; ".join(f"M {k}: {v:+.2f}" for k, v in row.items()) + f"  seen: {seen}")

    pull = out["pull_A"]
    if abs(pull) < 2:
        verdict = "M_t^AS agrees with the measured top mass in the Standard Model; it disagrees with FOUNDATION's 170.97 unless a resident moves one of them"
    else:
        sign = "lower" if pull > 0 else "raise"
        verdict = (f"M_t^AS is {abs(pull):.1f} sigma_tot from row A; residents that {sign} M_t^AS are favoured under asymptotic safety; "
                   "a closing mass would be a candidate prediction (owner first)")
    say()
    say("decision rule: " + verdict)
    passed = all(x.passed for x in g)
    say(f"all gates passed: {passed}; converged: {converged}; may be read: {passed and converged}")
    (d / "output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    study.record(d, meta, g, {**out, "draws_Mt_AS": [float(v) for v in draws], "verdict": verdict},
                 "cpu float64 (numpy)", passed and converged)


S0 = None

if __name__ == "__main__":
    main()
