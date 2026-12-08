"""The extension of study P2: with no resident it is the inherited engine; each added term is the converted printed one."""
from __future__ import annotations

import math

import numpy as np

from dessert import conventions as cv
from dessert import engine, extended, lifetime, matching, sm


def _x0():
    return matching.start([172.0, 173.34, 174.5], 125.2, 0.1180, 80.37)


def test_no_resident_is_the_engine():
    X = _x0()
    mu0 = np.array([172.0, 173.34, 174.5])
    a = engine.run(X, mu0, steps=400, device="cpu")
    b = extended.run(X, mu0, engine.MPL, steps=400)
    assert np.allclose(b["x"][:, :5], a["x"], rtol=0, atol=1e-12)
    assert np.allclose(b["lam_min"], a["lam_min"], rtol=0, atol=1e-12)


def _point(**kw):
    x = np.array([0.2, 0.3, 0.8, 0.6, 0.05, 0.4, 0.3, 0.1])[:, None]
    return extended._beta(x, np.array([10.0]), np.array([kw.get("tS", 0.0)]), np.array([kw.get("tN", 0.0)]),
                          np.array([kw.get("ngen", 1.0)]), 1)[:, 0], x[:, 0]


def test_singlet_terms_are_the_converted_khan_rakshit_ones():
    b, x = _point(tN=1e300)
    G1, G2, G3, Y, L, kap, ls, yn = x
    sm_only = sm.beta(x[:5, None], 1)[:, 0]
    assert math.isclose(b[4] - sm_only[4], sm.K / 2 * 0.5 * kap ** 2, rel_tol=1e-12)
    # 1407.6015 eq. 7 in their convention, then converted with from_khan_rakshit
    k, lamS_theirs = kap, 6 * ls
    assert cv.from_khan_rakshit(k, lamS_theirs) == (k, ls)
    assert math.isclose(b[6] * 2 / sm.K, (3 * lamS_theirs ** 2 + 12 * k ** 2) / 6, rel_tol=1e-12)
    eq6 = k * (4 * k + 12 * L + 6 * Y - 1.5 * 0.6 * G1 - 4.5 * G2 + lamS_theirs)
    assert math.isclose(b[5] * 2 / sm.K, eq6, rel_tol=1e-12)


def test_one_neutrino_generation_is_the_printed_formula():
    b, x = _point(tS=1e300, ngen=1.0)
    G1, G2, G3, Y, L, kap, ls, yn = x
    sm_only = sm.beta(x[:5, None], 1)[:, 0]
    # hep-ph/9904295 eq. 8: 16 pi^2 beta_Y = (3 Yt^2 - 3/4 g'^2 - 9/4 g2^2 + 5/2 Y^2) Y; d(y^2)/dt = y dy/d ln mu
    assert math.isclose(b[7], sm.K * yn * (3 * Y - 0.75 * 0.6 * G1 - 2.25 * G2 + 2.5 * yn), rel_tol=1e-12)
    # their 4 (lam Y^2 - Y^4) with lam_theirs = 2 lam_house, per unit d ln mu, halved for t = ln mu^2
    lam_t = 2 * L
    assert math.isclose(b[4] - sm_only[4], sm.K / 2 * 4 * (lam_t * yn - yn ** 2) / 2, rel_tol=1e-12)
    assert math.isclose(b[3] - sm_only[3], sm.K * yn * Y, rel_tol=1e-12)


def test_jump_is_added_once():
    X = _x0()[:1]
    a = extended.run(X, 173.34, 1e10, steps=200)
    b = extended.run(X, 173.34, 1e10, steps=200, M_J=1e6, dlam=0.01)
    # the jump changes the later running a little, so compare right after it at one loop with a short run
    c = extended.run(X, 173.34, 1e6 * 1.0001, steps=2000, M_J=1e6, dlam=0.01)
    d = extended.run(X, 173.34, 1e6 * 1.0001, steps=2000)
    assert abs((c["x"][0, 4] - d["x"][0, 4]) - 0.01) < 1e-5
    assert b["x"][0, 4] > a["x"][0, 4]


def test_hubble_and_lifetime():
    H = lifetime.hubble_gev()
    assert 1e-43 < H < 1e-41
    # a vacuum that never turns negative never decays; a deeper minimum decays more
    assert lifetime.ln_p0(0.01, 1e17) == -np.inf
    assert lifetime.ln_p0(-0.06, 1e17) > lifetime.ln_p0(-0.03, 1e17)


def test_yn2_from_mnu():
    # m = y^2 v^2 / M with v = 246/sqrt 2: round trip
    y2 = extended.yn2_from_mnu(0.05, 1e14)
    assert math.isclose(float(y2) * (246 / math.sqrt(2)) ** 2 / 1e14 * 1e9, 0.05, rel_tol=1e-12)


def _seesaw_x0():
    return matching.start(173.34, 125.15, 0.1184, 80.384)


def test_seesaw_bracket_ends_below_the_landau_pole():
    for ngen in (1, 3):
        b = lifetime.seesaw_bound(_seesaw_x0(), 173.34, engine.MPL, 0.05, ngen=ngen, steps=400)
        assert 12.0 < b < math.log10((246 / math.sqrt(2)) ** 2 / 0.05e-9)   # finite and with y_nu < 1


def test_empty_seesaw_bracket_fails_explicitly():
    import pytest
    with pytest.raises(ValueError):
        lifetime.seesaw_bound(_seesaw_x0(), 173.34, engine.MPL, 0.05, lo=15.5, steps=100)


def test_threshold_inside_a_step_does_not_move_the_result_with_the_step_count():
    X = _x0()[:1]
    a = extended.run(X, 173.34, 1e10, steps=300, M_S=3.3e4, lam_hS=0.3, lam_s=0.02)
    b = extended.run(X, 173.34, 1e10, steps=3000, M_S=3.3e4, lam_hS=0.3, lam_s=0.02)
    assert abs(a["x"][0, 4] - b["x"][0, 4]) < 1e-8


def test_singlet_two_loop_is_off_by_default_and_matches_the_generated_file():
    """Decision 0012: the default is one loop (every closed study); the two-loop terms are PyR@TE 3's, whose Standard
    Model part equals sm.beta exactly."""
    import importlib.util
    from pathlib import Path
    X = _x0()[:1]
    a = extended.run(X, 173.34, 1e12, steps=300, M_S=1e3, lam_hS=0.4, lam_s=0.05)
    b = extended.run(X, 173.34, 1e12, steps=300, M_S=1e3, lam_hS=0.4, lam_s=0.05, singlet_loops=1)
    assert np.array_equal(a["x"], b["x"])
    spec = importlib.util.spec_from_file_location(
        "pyr", Path(__file__).resolve().parents[1] / "data" / "generated" / "SMS_RGEs_pyrate.py")
    R = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(R)
    g1, g2, g3, yt, lam, kap, ls = 0.46, 0.64, 1.16, 0.93, 0.126, 0.4, 0.05
    k = 1 / (16 * math.pi ** 2)
    x = np.array([[g1 ** 2], [g2 ** 2], [g3 ** 2], [yt ** 2], [lam], [kap], [ls], [0.0]])
    two = extended._beta(x, np.array([10.0]), np.array([0.0]), np.array([1e300]), np.array([0.0]), 3, 2)[:, 0]
    one = extended._beta(x, np.array([10.0]), np.array([0.0]), np.array([1e300]), np.array([0.0]), 3, 1)[:, 0]
    d = two - one
    assert math.isclose(d[5], 0.5 * k ** 2 * R.beta_lamHS(2, g1, g2, yt, lam, kap, ls, g3), rel_tol=1e-12)
    assert math.isclose(d[6], 0.5 * k ** 2 * R.beta_lamS(2, kap, ls, g1, g2, yt), rel_tol=1e-12)
    lam_sm_only = R.beta_lambda_(2, g1, g2, yt, lam, 0.0, g3)
    assert math.isclose(d[4], 0.5 * k ** 2 * (R.beta_lambda_(2, g1, g2, yt, lam, kap, g3) - lam_sm_only), rel_tol=1e-12)
    yt_sm_only = R.beta_yt(2, g1, g2, g3, yt, lam, 0.0)
    assert math.isclose(d[3], yt * k ** 2 * (R.beta_yt(2, g1, g2, g3, yt, lam, kap) - yt_sm_only), rel_tol=1e-9)  # difference of ~142
    # the generated Standard Model two-loop part is sm.beta's
    xs = x[:5]
    d_sm = (sm.beta(xs, 2) - sm.beta(xs, 1))[:, 0]
    assert math.isclose(d_sm[4], 0.5 * k ** 2 * lam_sm_only, rel_tol=1e-12)
    assert math.isclose(d_sm[3], yt * k ** 2 * yt_sm_only, rel_tol=1e-12)
