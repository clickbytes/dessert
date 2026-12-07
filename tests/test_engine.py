"""The inherited instrument, pinned to the numbers SEED printed (PROVENANCE.md).

If any of these fails, the port changed the physics: nothing may be read from the engine until it passes again.
"""
from __future__ import annotations

import math
import re

import numpy as np
import pytest

from dessert import critical, engine, matching, qcd, sm

MH, AS, MW = 125.20, 0.1180, 80.3692  # the inputs of SEED iterations 146 and 164


def _draws(n, seed=3):
    rng = np.random.default_rng(seed)
    Mt = rng.uniform(168, 178, n)
    return matching.start(Mt, rng.uniform(123, 128, n), rng.uniform(0.114, 0.122, n), rng.uniform(80.3, 80.45, n)), Mt


def _rk4(x0, mu0, mu1, steps, loops=3):
    x = np.array(x0, dtype=float)
    t0, t1 = 2 * math.log(mu0), 2 * math.log(mu1)
    h = (t1 - t0) / steps
    for _ in range(steps):
        k1 = sm.beta(x, loops); k2 = sm.beta(x + h / 2 * k1, loops); k3 = sm.beta(x + h / 2 * k2, loops); k4 = sm.beta(x + h * k3, loops)
        x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return x


def test_matching_shapes():
    X, Mt = _draws(4)
    one = matching.start(Mt[2], 125.2, 0.118, 80.37)
    assert one.shape == (1, 5)
    assert np.allclose(matching.start(Mt, 125.2, 0.118, 80.37)[2], one[0], rtol=0, atol=1e-15)


def test_cpu_path_equals_plain_rk4():
    X, Mt = _draws(3)
    got = engine.run(X, Mt, steps=200, device="cpu")["x"]
    for i in range(3):
        assert np.allclose(got[i], _rk4(X[i], Mt[i], engine.MPL, 200), rtol=1e-13, atol=0)


def test_reference_point_of_buttazzo():
    # arXiv 1307.3536: lambda(M_Pl) = -0.0143 at M_t 173.34, M_h 125.15, alpha_s 0.1184. SEED iteration 164 printed -0.01436.
    out = engine.run(matching.start(173.34, 125.15, 0.1184, 80.384), 173.34, device="cpu")
    assert abs(out["x"][0, 4] + 0.01436) < 2e-5
    assert 1e9 < out["mu_cross"][0] < 1e11  # the instability scale, of order 1e10 GeV


def test_msbar_conversion_of_marquard():
    # arXiv 1502.01030: m_t = 163.643 GeV for M_t = 173.513 GeV with alpha_s(6)(m_t) = 0.1088 (SEED iteration 164, gate G1)
    assert abs(float(qcd.to_msbar(173.513, 0.1185, 4, a_fixed=0.1088)) - 163.643) < 0.003
    assert abs(float(qcd.alpha6(163.643, 0.1185)) - 0.1088) < 0.0003


def test_critical_masses_of_seed_iteration_164():
    # printed in SEED, experiments/2026-12-07-iter164/output-short-distance.txt
    # 24 bisection steps place the mass to 1e-6 GeV; the GPU is used when it is built (it equals the CPU path, tested below)
    M3 = float(critical.pole_mass(MH, AS, MW, it=24)[0])
    M4 = float(critical.pole_mass(MH, AS, MW, four=True, it=24)[0])
    assert abs(M3 - 170.972) < 0.002
    assert abs(M4 - 171.151) < 0.002
    assert abs(float(qcd.to_msbar(M3, AS, 3)) - 161.446) < 0.002
    assert abs(float(qcd.to_msbar(M4, AS, 4)) - 161.435) < 0.002  # the centre of sealed row E14


def test_slope_of_lambda_with_the_top_mass():
    # CHARTER.md section 3: d lambda(M_Pl) / d M_t = -0.00643 per GeV
    lo, hi = critical.lam_planck(np.array([170.5, 171.5]), MH, AS, MW, device="cpu")
    assert abs((hi - lo) + 0.00643) < 0.0001


def _cuh_as_python(loops):
    """Translate beta{loops} of beta.cuh into a Python function (the source is plain arithmetic)."""
    text = (engine.DLL.parent / "beta.cuh").read_text(encoding="utf-8")
    body = re.search(rf"void beta{loops}\(const T \*x, T \*d\) \{{\n(.*?)\n\}}", text, re.S).group(1)
    lines = ["def f(x):", "    d = [0.0] * 5"]
    for ln in body.splitlines():
        ln = ln.strip().rstrip(";")
        ln = ln.replace("const T G1 = x[0], G2 = x[1], G3 = x[2], Y = x[3], L = x[4]", "G1, G2, G3, Y, L = x")
        lines.append("    " + ln.replace("const T ", ""))
    lines.append("    return d")
    ns = {"T": float}
    exec("\n".join(lines), ns)
    return ns["f"]


@pytest.mark.parametrize("loops", [1, 2, 3])
def test_cuda_source_equals_the_python_beta(loops):
    f = _cuh_as_python(loops)
    X, _ = _draws(20, seed=loops)
    for x in X:
        assert np.allclose(np.array(f(list(x))), sm.beta(x, loops), rtol=1e-12, atol=1e-18)


gpu = pytest.mark.skipif(engine.gpu() is None, reason="gpu/rgegpu.dll not built or no GPU")


@gpu
def test_gpu_float64_equals_cpu():
    X, Mt = _draws(200)
    g = engine.run(X, Mt, steps=200, device="gpu")
    c = engine.run(X, Mt, steps=200, device="cpu")
    assert np.allclose(g["x"], c["x"], rtol=1e-10, atol=1e-15)
    assert np.array_equal(np.isnan(g["mu_cross"]), np.isnan(c["mu_cross"]))
    ok = ~np.isnan(c["mu_cross"])
    assert np.allclose(np.log(g["mu_cross"][ok]), np.log(c["mu_cross"][ok]), rtol=0, atol=1e-9)


@gpu
def test_gpu_float32_is_close_enough_for_a_search():
    X, Mt = _draws(200)
    g = engine.run(X, Mt, steps=200, device="gpu", precision=32)["x"][:, 4]
    c = engine.run(X, Mt, steps=200, device="cpu")["x"][:, 4]
    assert np.max(np.abs(g - c)) < 1e-4
