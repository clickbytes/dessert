"""The Standard Model running of `engine` plus residents of the desert, each switched on at its own scale (study P2).

The Standard Model part is `sm.beta` at three loops, unchanged. The residents add one-loop terms, as listed with their
sources and conversions in studies/P2-instrument/PLAN.md, section 1 (house convention: V = lambda |H|^4,
(1/2) lam_hS S^2 |H|^2 + (1/4) lam_s S^4). CPU, float64, RK4 in t = ln mu^2 like `engine._cpu`.

Residents (all optional, per point):
- a real singlet: lam_hS, lam_s, switched on at M_S (below it neither runs nor acts);
- N degenerate right-handed neutrinos with Yukawa y_nu (y_nu^2 given at M_N), switched on at M_N, with the tree-level
  matching jump of lambda at M_N;
- a tree-level jump dlam of lambda at a scale M_J (no running of its own).

State columns: g1^2, g2^2, g3^2, yt^2, lambda (as in `sm`), lam_hS, lam_s, y_nu^2.
"""
from __future__ import annotations

import numpy as np

from . import sm

K = sm.K
NCOL = 8
OFF = 1e300  # a threshold scale that is never reached


def _beta(x, t, tS, tN, ngen, loops):
    """dx/dt with t = ln mu^2. tS, tN: thresholds in t (arrays); ngen: number of degenerate neutrinos (array)."""
    G1, G2, G3, Y, L, kap, ls, yn = x
    out = np.zeros_like(x)
    out[:5] = sm.beta(x[:5], loops)
    s_on = (t >= tS).astype(float)
    n_on = (t >= tN).astype(float) * ngen
    gp2 = 0.6 * G1  # g'^2 from the SU(5)-normalised g1^2
    # the singlet (1407.6015 eqs. 6, 7 and the kappa^2/2 term, converted: their lam_S = 6 lam_s)
    out[4] += s_on * K / 2 * (0.5 * kap ** 2)
    out[5] = s_on * K / 2 * kap * (4 * kap + 12 * L + 6 * Y - 1.5 * gp2 - 4.5 * G2 + 6 * ls)
    out[6] = s_on * K / 2 * (18 * ls ** 2 + 2 * kap ** 2)
    # right-handed neutrinos (hep-ph/9904295 eq. 8, their lambda = 2 lambda_house; traces over ngen generations)
    out[4] += K / 2 * (4 * n_on * L * yn - 2 * n_on * yn ** 2)
    out[3] += K * n_on * yn * Y
    on1 = (t >= tN).astype(float)
    out[7] = on1 * K * yn * (3 * Y - 0.75 * gp2 - 2.25 * G2 + (1.5 + ngen) * yn)
    return out


def run(x0, mu0, mu1, steps=2000, loops=3, M_S=None, lam_hS=0.0, lam_s=0.0, M_N=None, yn2=0.0, ngen=3,
        M_J=None, dlam=0.0) -> dict:
    """Run every row of x0 (shape (n, 5), Standard Model couplings at mu0) to mu1 with the residents given.

    Scalars or arrays of length n. A resident whose scale is None is absent. Returns: x (n, 8) at mu1, lam_min and
    mu_min (smallest lambda on [mu0, mu1] and its scale), and the columns' names."""
    x0 = np.atleast_2d(np.asarray(x0, dtype=float))
    n = len(x0)

    def arr(v, fill):
        return np.broadcast_to(np.asarray(fill if v is None else v, dtype=float), (n,)).astype(float)

    t0 = arr(2 * np.log(np.asarray(mu0, dtype=float)), 0)
    t1 = arr(2 * np.log(np.asarray(mu1, dtype=float)), 0)
    tS = np.where(np.isnan(arr(None if M_S is None else M_S, np.nan)), OFF, 2 * np.log(arr(M_S, 1.0)))
    tN = np.where(np.isnan(arr(None if M_N is None else M_N, np.nan)), OFF, 2 * np.log(arr(M_N, 1.0)))
    tJ = np.where(np.isnan(arr(None if M_J is None else M_J, np.nan)), OFF, 2 * np.log(arr(M_J, 1.0)))
    ng, dl = arr(ngen, 0), arr(dlam, 0)

    x = np.zeros((NCOL, n))
    x[:5] = x0.T
    x[5], x[6], x[7] = arr(lam_hS, 0), arr(lam_s, 0), arr(yn2, 0)
    # The step grid has a breakpoint exactly at every threshold inside (t0, t1), so no threshold falls inside an RK4
    # step (attempt 2 of P2, decision 0005). Steps are spread uniformly between breakpoints, `steps` in all.
    span = np.where(t1 > t0, t1 - t0, 1.0)

    def index_of(tt):
        """(k, t) of a threshold: k = 0 if already on at t0, steps + 1 if never reached, else its grid index."""
        inside = (tt > t0) & (tt < t1)
        k = np.where(tt <= t0, 0, np.where(tt > t1, steps + 1, steps))
        k = np.where(inside, np.clip(np.rint(steps * (tt - t0) / span), 1, steps - 1), k).astype(int)
        return k, np.where(inside, tt, np.where(k == 0, t0, t1))

    kS, tbS = index_of(tS)
    kN, tbN = index_of(tN)
    kJ, tbJ = index_of(tJ)
    bk = np.stack([np.zeros(n, int), np.minimum(kS, steps), np.minimum(kN, steps), np.minimum(kJ, steps),
                   np.full(n, steps)])
    bt = np.stack([t0, tbS, tbN, tbJ, t1])
    order = np.argsort(bk, axis=0, kind="stable")
    bk, bt = np.take_along_axis(bk, order, 0), np.take_along_axis(bt, order, 0)

    def grid(k):
        """The time of grid index k (0..steps) on every row."""
        out = bt[-1].copy()
        for j in range(4):
            ka, kb = bk[j], bk[j + 1]
            seg = (k >= ka) & (k <= kb) & (kb > ka)
            out = np.where(seg, bt[j] + (k - ka) / np.maximum(kb - ka, 1) * (bt[j + 1] - bt[j]), out)
        return np.where(k >= steps, t1, out)

    def on(kth, k):
        return np.where(k >= kth, -OFF, OFF)

    nseen, jseen = kN == 0, kJ == 0
    x[4] += np.where(nseen, 2.5 * ng * x[7] ** 2 * K, 0) + np.where(jseen, dl, 0)
    lmin, tmin = x[4].copy(), t0.copy()
    ta = grid(0)
    for k in range(steps):
        tb = grid(k + 1)
        h = tb - ta
        tSk, tNk = on(kS, k), on(kN, k)   # a threshold is on from the step that starts at its grid index
        k1 = _beta(x, ta, tSk, tNk, ng, loops)
        k2 = _beta(x + h / 2 * k1, ta + h / 2, tSk, tNk, ng, loops)
        k3 = _beta(x + h / 2 * k2, ta + h / 2, tSk, tNk, ng, loops)
        k4 = _beta(x + h * k3, tb, tSk, tNk, ng, loops)
        x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        # tree-level jumps when a threshold is crossed going up (hep-ph/9904295: lambda below M is lower by
        # 5 Y^4 K in their convention, i.e. (5/2) N y^4 K in ours)
        cross_n = (~nseen) & (k + 1 >= kN)
        x[4] += np.where(cross_n, 2.5 * ng * x[7] ** 2 * K, 0)
        nseen |= cross_n
        cross_j = (~jseen) & (k + 1 >= kJ)
        x[4] += np.where(cross_j, dl, 0)
        jseen |= cross_j
        low = x[4] < lmin
        lmin, tmin = np.where(low, x[4], lmin), np.where(low, tb, tmin)
        ta = tb
    return {"x": x.T.copy(), "lam_min": lmin, "mu_min": np.exp(tmin / 2),
            "columns": ("g1^2", "g2^2", "g3^2", "yt^2", "lambda", "lam_hS", "lam_s", "y_nu^2")}


def yn2_from_mnu(m_nu_eV, M_N, v=246.0 / np.sqrt(2)):
    """y_nu^2 at M_N from the light mass: m_nu = y_nu^2 v^2 / M_N (hep-ph/9904295: m_D = Y v / sqrt 2, m = m_D^2 / M)."""
    return np.asarray(m_nu_eV, dtype=float) * 1e-9 * np.asarray(M_N, dtype=float) / v ** 2
