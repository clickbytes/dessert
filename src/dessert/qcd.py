"""The strong coupling at high scale and the MS-bar top mass m_t(m_t).

Ported from SEED, experiments/2026-12-07-iter164/short_distance.py (see PROVENANCE.md).
- alpha6: alpha_s at mu from alpha_s^(5)(M_Z), four-loop beta function with n_f = 5, taken as continuous at mu
  (the two-loop decoupling term, (11/72)(alpha_s/pi)^2, moves alpha_s by about 2e-5 and is neglected).
- to_msbar: solves M = m (1 + sum_k c_k a^k), a = alpha_s^(6)(m), with the coefficients of Marquard, Smirnov,
  Smirnov and Steinhauser, arXiv 1502.01030, eq. 14.
"""
from __future__ import annotations

import math

import numpy as np

MZ = 91.1876
C = (0.4244, 0.8345, 2.375, 8.49)
_Z3 = 1.2020569031595942
_NF = 5
B0 = (11 - 2 * _NF / 3) / 4
B1 = (102 - 38 * _NF / 3) / 16
B2 = (2857 / 2 - 5033 * _NF / 18 + 325 * _NF ** 2 / 54) / 64
B3 = (149753 / 6 + 3564 * _Z3 - (1078361 / 162 + 6508 * _Z3 / 27) * _NF + (50065 / 162 + 6472 * _Z3 / 81) * _NF ** 2
      + 1093 * _NF ** 3 / 729) / 256


def alpha6(mu, as_mz, steps=200):
    a = np.asarray(as_mz, dtype=float) / math.pi
    mu = np.asarray(mu, dtype=float)
    h = (2 * np.log(mu) - 2 * math.log(MZ)) / steps  # in ln mu^2

    def f(x):
        return -(B0 * x ** 2 + B1 * x ** 3 + B2 * x ** 4 + B3 * x ** 5)

    for _ in range(steps):
        k1 = f(a); k2 = f(a + h / 2 * k1); k3 = f(a + h / 2 * k2); k4 = f(a + h * k3)
        a = a + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return a * math.pi


def series(a, n):
    return sum(C[k] * a ** (k + 1) for k in range(n))


def to_msbar(M, as_mz, n, a_fixed=None):
    """m_t(m_t) from the pole mass M at n loops (n = 3 or 4)."""
    M = np.asarray(M, dtype=float)
    m = M / 1.06
    for _ in range(40):
        a = a_fixed if a_fixed is not None else alpha6(m, as_mz)
        m = M / (1 + series(a, n))
    return m
