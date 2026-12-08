"""Study P15: which scalars can fill the meter (class T, a sudden push; class L, a gradual push), on the tangency
statistic, with the witness of each (PLAN.md, frozen)."""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from dessert import engine, extended, matching, sm, study  # noqa: E402

D, META = study.open_run(__file__)
IN = (172.60, 125.20, 0.1180, 80.3692)          # P7 row A
X0 = matching.start(*IN)
MPL, K = engine.MPL, sm.K
V, ALPHA, MH, MNU = 246.22, 1 / 127.95, 125.20, 0.05e-9   # GeV
FOURPI = 4 * math.pi
STEPS = 2000
MASSES_T = (1e3, 1e4, 1e6, 1e8, 1e10, 3e10)
MASSES_L = (1e3, 1e4, 1e6, 1e8, 1e10)
SIN_MAX, T_COND, T_MARG = 0.216, (-0.021, 0.047), (-0.08, 0.12)
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def beta(y, on, N, db, trip):
    """dy/dt with t = ln mu^2. y = (g1^2, g2^2, g3^2, yt^2, lambda, lam_p, lam_X), shape (7, n).
    on: resident switched on; N: its real components; db: one-loop gauge coefficients it adds (b1 SU(5), b2, b3);
    trip: add the real triplet's own gauge terms in the portal and self-coupling (PLAN section 4, variant)."""
    G1, G2, G3, Y, L, lp, lx = y
    out = np.zeros_like(y)
    out[:5] = sm.beta(y[:5], 3)
    if not on:
        return out
    gp2 = 0.6 * G1
    out[0] += K * db[0] * G1 ** 2
    out[1] += K * db[1] * G2 ** 2
    out[2] += K * db[2] * G3 ** 2
    out[4] += K / 2 * (N / 2) * lp ** 2
    bp = lp * (12 * L + 2 * (N + 2) * lx + 4 * lp + 6 * Y - 4.5 * G2 - 1.5 * gp2)
    bx = 2 * lp ** 2 + 2 * (N + 8) * lx ** 2
    if trip:
        bp = bp - 12 * G2 * lp + 6 * G2 ** 2
        bx = bx - 24 * G2 * lx + 12 * G2 ** 2
    out[5] = K / 2 * bp
    out[6] = K / 2 * bx
    return out


def integrate(y, mu_a, mu_b, steps, on, N=0, db=(0.0, 0.0, 0.0), trip=False):
    """RK4 from mu_a to mu_b. Returns the state at mu_b, the smallest lambda on the grid (both ends included) and the
    largest |lambda|, |lam_p|, |lam_X| on the grid."""
    y = np.array(y, dtype=float)
    ta, tb = 2 * math.log(mu_a), 2 * math.log(mu_b)
    h = (tb - ta) / steps
    lmin = y[4].copy()
    cmax = np.max(np.abs(y[4:7]), axis=0)
    with np.errstate(all="ignore"):
        for _ in range(steps):
            k1 = beta(y, on, N, db, trip)
            k2 = beta(y + h / 2 * k1, on, N, db, trip)
            k3 = beta(y + h / 2 * k2, on, N, db, trip)
            k4 = beta(y + h * k3, on, N, db, trip)
            y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            lmin = np.where(np.isfinite(y[4]) & np.isfinite(lmin), np.minimum(lmin, y[4]), np.nan)
            cmax = np.fmax(cmax, np.max(np.abs(np.nan_to_num(y[4:7], nan=np.inf)), axis=0))
    return y, lmin, cmax


def below(x0, mu0, mu1, M, steps):
    """The Standard Model segment from mu0 to the threshold M; the grid has a point at M, as in dessert.extended."""
    frac = (math.log(M) - math.log(mu0)) / (math.log(mu1) - math.log(mu0))
    s1 = int(min(max(round(steps * frac), 1), steps - 1))
    y0 = np.zeros((7, 1))
    y0[:5, 0] = np.asarray(x0, dtype=float).reshape(5)
    yM, lmin1, _ = integrate(y0, mu0, M, s1, False)
    return yM, float(lmin1[0]), steps - s1


def above(yM, M, mu1, s2, param, kind, N=0, db=(0.0, 0.0, 0.0), trip=False, lx0=0.0):
    """n copies from M to mu1 with the resident on. kind 'jump': lambda += param at M. kind 'portal': lam_p(M) = param."""
    param = np.atleast_1d(np.asarray(param, dtype=float))
    y = np.repeat(yM, len(param), axis=1)
    if kind == "jump":
        y[4] = y[4] + param
    else:
        y[5] = param
    y[6] = lx0
    return integrate(y, M, mu1, s2, True, N, db, trip)


def solve(M, kind, lo, hi, steps=STEPS, rounds=3, **kw):
    """The smallest jump or portal for which lambda is never negative on [M_t, M_Pl] (tangency), by `rounds` nested
    grids of 65 points; the state returned is the grid column of the solution. None if there is none in [lo, hi]."""
    yM, lmin1, s2 = below(X0[0], IN[0], MPL, M, steps)
    if lmin1 < 0:
        return None
    for _ in range(rounds):
        grid = np.linspace(lo, hi, 65)
        y, lmin2, cmax = above(yM, M, MPL, s2, grid, kind, **kw)
        ok = np.isfinite(lmin2) & (lmin2 >= 0)
        if not ok.any():
            return None
        i = int(np.argmax(ok))
        if i == 0:
            break
        lo, hi = grid[i - 1], grid[i]
    return {"p": float(grid[i]), "y": y[:, i].copy(), "lmin": float(lmin2[i]), "cmax": float(cmax[i])}


def change(M, kind, s, **kw):
    """Relative change of the solution when the steps are doubled: one grid of 65 points within 2 % of it. A solution
    that leaves that bracket counts as a change of 2 % or more (not converged)."""
    s4 = solve(M, kind, 0.98 * s["p"], 1.02 * s["p"], steps=2 * STEPS, rounds=1, **kw)
    return 1.0 if s4 is None else abs(s4["p"] - s["p"]) / s["p"]


# ---------------------------------------------------------------- gates
say(f"P15: residents on the tangency meter; CPU float64, {STEPS} steps (convergence against {2 * STEPS})")
g = [study.Gate(x["name"], x["target"], x["tolerance"]) for x in META["gate"]]
XREF = matching.start(173.34, 125.15, 0.1184, 80.384)
yr = np.zeros((7, 1)); yr[:5, 0] = XREF[0]
g[0].check(float(integrate(yr, 173.34, MPL, STEPS, False)[0][4, 0]))
KR = np.array([5 / 3 * 0.358725 ** 2, 0.648184 ** 2, 1.16449 ** 2, 0.935644 ** 2, 0.126971])
yM, _, s2 = below(KR, 173.1, 1.2e19, 620.0, STEPS)
g[1].check(float(above(yM, 620.0, 1.2e19, s2, [0.185], "portal", N=1, lx0=1 / 6)[0][4, 0]))
yM, _, s2 = below(X0[0], IN[0], MPL, 1e3, STEPS)
mine = float(above(yM, 1e3, MPL, s2, [0.2], "portal", N=1, lx0=0.1)[0][4, 0])
ref = float(extended.run(X0, IN[0], MPL, steps=STEPS, M_S=1e3, lam_hS=0.2, lam_s=0.1)["x"][0, 4])
g[2].check(mine - ref)
yM, _, s2 = below(X0[0], IN[0], MPL, 1e8, STEPS)
mine = float(above(yM, 1e8, MPL, s2, [0.01], "jump")[0][4, 0])
ref = float(extended.run(X0, IN[0], MPL, steps=STEPS, M_J=1e8, dlam=0.01)["x"][0, 4])
g[3].check(mine - ref)
for x in g:
    say(x.line())
passed = all(x.passed for x in g)

# ---------------------------------------------------------------- the Standard Model line
y0 = np.zeros((7, 1)); y0[:5, 0] = X0[0]
grid_mu = np.logspace(math.log10(IN[0]), math.log10(MPL), 801)
prof = [y0[:, 0].copy()]
yy = y0
for a, b in zip(grid_mu[:-1], grid_mu[1:]):
    yy, _, _ = integrate(yy, a, b, 4, False)
    prof.append(yy[:, 0].copy())
prof = np.array(prof)
lam_sm = prof[:, 4]
ic = int(np.argmax(lam_sm < 0))
L10 = np.log10(grid_mu)
MU_INST = 10 ** (L10[ic - 1] - lam_sm[ic - 1] * (L10[ic] - L10[ic - 1]) / (lam_sm[ic] - lam_sm[ic - 1]))
im = int(lam_sm.argmin())
say()
say(f"Standard Model, row A: lambda(M_Pl) = {lam_sm[-1]:+.5f}; lambda = 0 at {MU_INST:.3e} GeV (the instability scale); "
    f"smallest lambda {lam_sm[im]:+.5f} at {grid_mu[im]:.2e} GeV")
numbers = {"lam_sm_MPL": float(lam_sm[-1]), "mu_instability": float(MU_INST), "lam_sm_min": float(lam_sm[im]),
           "mu_min": float(grid_mu[im])}
worst = 0.0

# ---------------------------------------------------------------- part B: class T
say()
say("Part B, class T (sudden push): the jump of tangency and the witnesses")
FIELDS = (("S   (1,1)_0", (0.0, 0.0, 0.0), {}), ("Xi  (1,3)_0", (0.0, 1 / 3, 0.0), {}),
          ("Xi1 (1,3)_1", (3 / 5, 2 / 3, 0.0), {}),
          ("Xi  variant: portal and self-coupling from zero", (0.0, 1 / 3, 0.0), {"N": 3, "trip": True}))
tabT = {}
for name, db, kw in FIELDS:
    key = name.split()[0] + ("_variant" if "variant" in name else "")
    tabT[key] = []
    say(f"  {name}")
    for M in MASSES_T:
        s = solve(M, "jump", 0.0, 0.03, db=db, **kw)
        if s is None:
            say(f"    M = {M:8.1e} GeV: no solution")
            tabT[key].append({"M": M, "dlam": None})
            continue
        d = s["p"]
        worst = max(worst, change(M, "jump", s, db=db, **kw))
        row = {"M": M, "dlam": d, "g2_MPL": math.sqrt(s["y"][1]), "g1_MPL": math.sqrt(s["y"][0]),
               "lam_p_MPL": float(s["y"][5]), "lam_X_MPL": float(s["y"][6]), "cmax": s["cmax"]}
        txt = f"    M = {M:8.1e} GeV: jump {d:.5f}; g2(M_Pl) {row['g2_MPL']:.4f}"
        if key == "S":
            row["sin_theta"] = math.sqrt(2 * d * V ** 2 / (M ** 2 - MH ** 2))
            txt += f"; |sin theta| {row['sin_theta']:.2e}"
        if key.startswith("Xi") and not key.startswith("Xi1"):
            row["T"] = 2 * d * V ** 2 / (ALPHA * M ** 2)
            txt += f"; T {row['T']:+.2e}"
            if kw:
                txt += f"; lam_p(M_Pl) {row['lam_p_MPL']:.3f}, lam_Xi(M_Pl) {row['lam_X_MPL']:.3f}"
        if key == "Xi1":
            row["T"] = -d * V ** 2 / (ALPHA * M ** 2)
            row["v_Delta_GeV"] = math.sqrt(d / 2) * V ** 2 / M
            row["y_nu"] = MNU / row["v_Delta_GeV"]
            txt += (f"; T {row['T']:+.2e}; v_Delta {row['v_Delta_GeV']:.3e} GeV; y = m_nu/v_Delta {row['y_nu']:.2e}; "
                    f"g1(M_Pl) {row['g1_MPL']:.4f}")
        say(txt)
        tabT[key].append(row)
numbers["class_T"] = tabT


def dlam_at(key, M):
    """The jump of tangency at mass M: linear in log M between the planned masses, flat outside."""
    rows = [r for r in tabT[key] if r["dlam"] is not None]
    return float(np.interp(math.log10(M), [math.log10(r["M"]) for r in rows], [r["dlam"] for r in rows]))


def lower_edge(f, bound):
    """Smallest mass at which the witness f(M) is within the bound (f falls with M); bisection in log M."""
    lo, hi = math.log10(130.0), math.log10(MU_INST)
    if f(10 ** hi) > bound:
        return None
    if f(10 ** lo) <= bound:
        return 10 ** lo
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if f(10 ** mid) <= bound else (mid, hi)
    return 10 ** hi


win = {}
win["S"] = lower_edge(lambda M: math.sqrt(2 * dlam_at("S", M) * V ** 2 / (M ** 2 - MH ** 2)), SIN_MAX)
win["Xi_cond"] = lower_edge(lambda M: 2 * dlam_at("Xi", M) * V ** 2 / (ALPHA * M ** 2), T_COND[1])
win["Xi_marg"] = lower_edge(lambda M: 2 * dlam_at("Xi", M) * V ** 2 / (ALPHA * M ** 2), T_MARG[1])
win["Xi1_cond"] = lower_edge(lambda M: dlam_at("Xi1", M) * V ** 2 / (ALPHA * M ** 2), -T_COND[0])
win["Xi1_marg"] = lower_edge(lambda M: dlam_at("Xi1", M) * V ** 2 / (ALPHA * M ** 2), -T_MARG[0])
say()
say(f"  mass windows (upper end: the instability scale {MU_INST:.2e} GeV):")
say(f"    S  : from {win['S']:.0f} GeV (|sin theta| < {SIN_MAX})")
say(f"    Xi : from {win['Xi_cond']:.0f} GeV (T < {T_COND[1]}, conditional at S = 0); from {win['Xi_marg']:.0f} GeV (T < {T_MARG[1]}, marginal)")
say(f"    Xi1: from {win['Xi1_cond']:.0f} GeV (T > {T_COND[0]}, conditional); from {win['Xi1_marg']:.0f} GeV (T > {T_MARG[0]}, marginal)")
d1 = dlam_at("Xi1", win["Xi1_cond"]); d2 = dlam_at("Xi1", MU_INST)
y_lo = MNU / (math.sqrt(d1 / 2) * V ** 2 / win["Xi1_cond"]); y_hi = MNU / (math.sqrt(d2 / 2) * V ** 2 / MU_INST)
say(f"    Xi1: neutrino Yukawa scale y = m_nu/v_Delta runs from {y_lo:.1e} (lower edge) to {y_hi:.1e} (instability scale)")
numbers["windows"] = {k: (None if v is None else float(v)) for k, v in win.items()}
numbers["Xi1_y_range"] = [y_lo, y_hi]
killed_T = [k for k in ("S", "Xi_cond", "Xi1_cond") if win[k] is None]
say(f"  killed in class T: {killed_T if killed_T else 'none'}")

# ---------------------------------------------------------------- part C: class L
say()
say("Part C, class L (gradual push): the smallest portal lam_p(M) of tangency, gauge-neutral proxy, lam_X(M) = 0")
tabL = {}
for N, lx0 in ((1, 0.0), (2, 0.0), (4, 0.0), (12, 0.0), (1, 0.1)):
    key = f"N{N}" + ("_lx0.1" if lx0 else "")
    tabL[key] = []
    say(f"  N = {N}" + (" (variant lam_X(M) = 0.1, the choice of P3)" if lx0 else ""))
    for M in MASSES_L:
        s = solve(M, "portal", 0.0, 4.0, N=N, lx0=lx0)
        if s is None:
            say(f"    M = {M:8.1e} GeV: no perturbative solution below lam_p = 4")
            tabL[key].append({"M": M, "lam_p": None})
            continue
        worst = max(worst, change(M, "portal", s, N=N, lx0=lx0))
        masked = s["cmax"] > FOURPI
        row = {"M": M, "lam_p": s["p"], "lam_p_MPL": float(s["y"][5]), "lam_X_MPL": float(s["y"][6]),
               "cmax": s["cmax"], "masked": bool(masked), "N_lam_p2": N * s["p"] ** 2}
        say(f"    M = {M:8.1e} GeV: lam_p {s['p']:.4f} (N lam_p^2 = {row['N_lam_p2']:.3f}); at M_Pl: lam_p {row['lam_p_MPL']:.3f}, "
            f"lam_X {row['lam_X_MPL']:.3f}; largest coupling on the way {s['cmax']:.2f}" + ("  MASKED (> 4 pi)" if masked else ""))
        tabL[key].append(row)
numbers["class_L"] = tabL

# ---------------------------------------------------------------- part D: Landau poles of g2
say()
say("Part D, one-loop pole of g2 for a complex scalar SU(2) n-plet at M (kill: below M_Pl)")
tabD = []
for M in (1e3, 1e6, 1e10):
    a2 = float(np.interp(math.log10(M), L10, prof[:, 1])) / FOURPI
    for n in (3, 5, 7, 9):
        b = -19 / 6 + n * (n * n - 1) / 36
        if b <= 0:
            say(f"    M = {M:.0e} GeV, n = {n}: b2' = {b:+.3f}, no pole")
            tabD.append({"M": M, "n": n, "b2": b, "log10_pole": None, "killed": False})
            continue
        lp = math.log10(M) + 2 * math.pi / (b * a2) / math.log(10)
        kill = lp < math.log10(MPL)
        say(f"    M = {M:.0e} GeV, n = {n}: b2' = {b:+.3f}, pole at 10^{lp:.1f} GeV" + ("  KILLED" if kill else ""))
        tabD.append({"M": M, "n": n, "b2": b, "log10_pole": lp, "killed": bool(kill)})
numbers["landau"] = tabD

converged = worst < 0.01
say()
say(f"convergence (largest relative change of a jump or portal, {STEPS} against {2 * STEPS} steps): {worst:.1e}; "
    f"all gates passed: {passed}; may be read: {passed and converged}")
(D / "output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
study.record(D, META, g, numbers, "cpu float64 (numpy)", passed and converged)
