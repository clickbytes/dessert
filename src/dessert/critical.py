"""The condition lambda(M_Pl) = 0: the Standard Model value of lambda at the Planck scale and the critical top mass.

Ported from SEED, experiments/2026-12-07-iter164/short_distance.py (see PROVENANCE.md).
"""
from __future__ import annotations

import numpy as np

from . import engine, matching, qcd

STEPS = 800


def lam_planck(Mt, Mh, a3, MW, dlam=0.0, dyt=0.0, mu1=engine.MPL, device="auto"):
    """lambda_SM at mu1 (default: the Planck mass) for pole mass Mt and the other inputs. Vectorised."""
    X = matching.start(Mt, Mh, a3, MW, dlam, dyt)
    return engine.run(X, np.broadcast_to(np.asarray(Mt, dtype=float), (len(X),)), mu1=mu1, steps=STEPS, device=device)["x"][:, 4]


def dyt4(M, a3):
    """The four-loop QCD term in the y_t matching at fixed pole mass: -y_t c4 a^4 / (1 + c1 a + c2 a^2 + c3 a^3)."""
    m = qcd.to_msbar(M, a3, 3)
    a = qcd.alpha6(m, a3)
    return -matching.yt(M, a3) * qcd.C[3] * a ** 4 / (1 + qcd.series(a, 3))


def pole_mass(Mh, a3, MW, dlam=0.0, dyt=0.0, four=False, lo=165.0, hi=180.0, it=40, device="auto"):
    """The pole mass at which lambda(M_Pl) = 0, by bisection (a larger M_t lowers lambda(M_Pl)). Vectorised.

    four=True adds the four-loop QCD term to the y_t matching (the chain of SEED iteration 164)."""
    Mh, a3, MW, dlam, dyt = np.broadcast_arrays(*(np.atleast_1d(np.asarray(v, dtype=float)) for v in (Mh, a3, MW, dlam, dyt)))
    lo = np.full(Mh.shape, lo); hi = np.full(Mh.shape, hi)
    for _ in range(it):
        mid = (lo + hi) / 2
        extra = dyt4(mid, a3) if four else 0.0
        pos = lam_planck(mid, Mh, a3, MW, dlam, dyt + extra, device=device) > 0
        lo = np.where(pos, mid, lo); hi = np.where(pos, hi, mid)
    return (lo + hi) / 2


def msbar_mass(Mh, a3, MW, dlam=0.0, dyt=0.0, four=True, device="auto"):
    """m_t(m_t) at which lambda(M_Pl) = 0: the pole chain converted at the same loop order."""
    M = pole_mass(Mh, a3, MW, dlam, dyt, four=four, device=device)
    return qcd.to_msbar(M, np.broadcast_to(np.asarray(a3, dtype=float), M.shape), 4 if four else 3)
