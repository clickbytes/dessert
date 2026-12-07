"""Couplings at mu = M_t from the measured masses: the fits of Buttazzo et al., arXiv 1307.3536, eqs. 55 to 60.

Copied from SEED, experiments/2026-12-07-iter146/match146.py (see PROVENANCE.md), vectorised.
dlam and dyt shift lambda(M_t) and y_t(M_t); their theory errors are 0.00030 and 0.00050.
"""
from __future__ import annotations

import math

import numpy as np

DLAM_TH, DYT_TH = 0.00030, 0.00050


def yt(Mt, a3):
    """y_t(mu = M_t), eq. 57 (QCD to three loops)."""
    return 0.93690 + 0.00556 * (Mt - 173.34) - 0.00042 * (a3 - 0.1184) / 0.0007


def start(Mt, Mh, a3, MW, dlam=0.0, dyt=0.0) -> np.ndarray:
    """State x = (g1^2, g2^2, g3^2, yt^2, lambda) at mu = M_t, shape (n, 5)."""
    Mt, Mh, a3, MW, dlam, dyt = np.broadcast_arrays(*(np.asarray(a, dtype=float) for a in (Mt, Mh, a3, MW, dlam, dyt)))
    dt, dh, d3, dw = Mt - 173.34, Mh - 125.15, (a3 - 0.1184) / 0.0007, (MW - 80.384) / 0.014
    lam = 0.12604 + 0.00206 * dh - 0.00004 * dt + dlam
    y = yt(Mt, a3) + dyt
    g2 = 0.64779 + 0.00004 * dt + 0.00011 * dw
    gY = 0.35830 + 0.00011 * dt - 0.00020 * dw
    g3 = 1.1666 + 0.00314 * d3 - 0.00046 * dt
    x = np.array([(math.sqrt(5 / 3) * gY) ** 2, g2 ** 2, g3 ** 2, y ** 2, lam], dtype=float)
    return np.atleast_2d(x.T.reshape(-1, 5))
