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
    h = (t1 - t0) / steps
    t = t0.copy()
    # residents whose scale is at or below the start act from the start
    nbelow, jbelow = tN <= t0, tJ <= t0
    x[4] += np.where(nbelow, 2.5 * ng * x[7] ** 2 * K, 0) + np.where(jbelow, dl, 0)
    nseen, jseen = nbelow.copy(), jbelow.copy()
    lmin, tmin = x[4].copy(), t0.copy()
    for _ in range(steps):
        k1 = _beta(x, t, tS, tN, ng, loops)
        k2 = _beta(x + h / 2 * k1, t + h / 2, tS, tN, ng, loops)
        k3 = _beta(x + h / 2 * k2, t + h / 2, tS, tN, ng, loops)
        k4 = _beta(x + h * k3, t + h, tS, tN, ng, loops)
        x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        t = t + h
        # tree-level jumps when a threshold is crossed going up (hep-ph/9904295: lambda below M is lower by
        # 5 Y^4 K in their convention, i.e. (5/2) N y^4 K in ours)
        cross_n = (~nseen) & (t >= tN)
        x[4] += np.where(cross_n, 2.5 * ng * x[7] ** 2 * K, 0)
        nseen |= cross_n
        cross_j = (~jseen) & (t >= tJ)
        x[4] += np.where(cross_j, dl, 0)
        jseen |= cross_j
        low = x[4] < lmin
        lmin, tmin = np.where(low, x[4], lmin), np.where(low, t, tmin)
    return {"x": x.T.copy(), "lam_min": lmin, "mu_min": np.exp(tmin / 2),
            "columns": ("g1^2", "g2^2", "g3^2", "yt^2", "lambda", "lam_hS", "lam_s", "y_nu^2")}


def yn2_from_mnu(m_nu_eV, M_N, v=246.0 / np.sqrt(2)):
    """y_nu^2 at M_N from the light mass: m_nu = y_nu^2 v^2 / M_N (hep-ph/9904295: m_D = Y v / sqrt 2, m = m_D^2 / M)."""
    return np.asarray(m_nu_eV, dtype=float) * 1e-9 * np.asarray(M_N, dtype=float) / v ** 2
