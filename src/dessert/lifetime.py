"""The probability that the electroweak vacuum has decayed in our past light cone (Buttazzo et al., arXiv 1307.3536,
section 6.3, eqs. 80 to 83), and the seesaw mass at which it reaches one (study P2, gate 9; decision 0003).

    S = 8 pi^2 / (3 |lambda(Lambda_B)|)                 (eq. 81, tree-level bounce)
    P0 = 0.15 Lambda_B^4 / H0^4 exp(-S)                 (eq. 83)

Lambda_B is the scale of the smallest lambda on the run (the paper: "roughly ... minimising lambda(Lambda_B)"); if the
minimum is at the end of the run, lambda there (the paper: lambda(M_Pl) for Lambda_B > M_Pl).
H0 = 67.4 km/s/Mpc (the paper, under eq. 82), converted to GeV with scipy.constants.
"""
from __future__ import annotations

import math

import numpy as np
from scipy import constants as c

from . import extended

H0_KM_S_MPC = 67.4


def hubble_gev(h0_km_s_mpc=H0_KM_S_MPC) -> float:
    """H0 as an energy in GeV: hbar * H0."""
    h0_per_s = h0_km_s_mpc * 1e3 / (1e6 * c.parsec)
    return c.hbar * h0_per_s / c.e / 1e9


def ln_p0(lam_min, mu_min, h0=None):
    """ln P0 from the smallest lambda and its scale. -inf where lambda never turns negative."""
    lam_min, mu_min = np.asarray(lam_min, dtype=float), np.asarray(mu_min, dtype=float)
    H = hubble_gev() if h0 is None else h0
    with np.errstate(divide="ignore"):
        S = np.where(lam_min < 0, 8 * math.pi ** 2 / (3 * np.abs(lam_min)), np.inf)
    return math.log(0.15) + 4 * np.log(mu_min / H) - S


def seesaw_bound(x0, mu0, mu1, m_nu_eV=0.05, ngen=3, lo=11.0, hi=16.0, it=50, steps=2000, y_max=1.0):
    """log10 of the M_N (GeV) at which ln P0 = 0, by bisection in log10 M_N on [lo, hi]. NaN if no sign change.

    x0: Standard Model couplings at mu0 (one row). Larger M_N means a larger y_nu and a deeper minimum.
    The bracket ends where y_nu = y_max (default 1), below the Landau pole of y_nu; a bracket that reaches a larger
    y_nu is cut there. A value that is not finite inside the bracket raises ValueError (attempt 1 returned NaN)."""
    v = 246.0 / math.sqrt(2)
    hi = min(hi, math.log10(y_max ** 2 * v ** 2 / (m_nu_eV * 1e-9)))
    if hi <= lo:
        raise ValueError(f"bracket [{lo}, {hi}] is empty: y_nu = {y_max} is reached below M_N = 10^{lo} GeV")

    def f(lm):
        M = 10.0 ** lm
        r = extended.run(x0, mu0, mu1, steps=steps, M_N=M, yn2=extended.yn2_from_mnu(m_nu_eV, M), ngen=ngen)
        val = float(ln_p0(r["lam_min"], r["mu_min"])[0])
        if not np.isfinite(val) and val != -np.inf:
            raise ValueError(f"ln P0 is not finite at log10 M_N = {lm}")
        return val

    flo, fhi = f(lo), f(hi)
    if not (flo < 0 < fhi):
        return float("nan")
    for _ in range(it):
        mid = (lo + hi) / 2
        if f(mid) < 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2
