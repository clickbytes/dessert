"""The framework's own rules: the audit is clean, a run refuses an unfrozen or altered plan, conventions convert as stated."""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

from dessert import conventions as cv
from dessert import study

ROOT = Path(__file__).resolve().parents[1]


def _tool():
    spec = importlib.util.spec_from_file_location("dessert_tool", ROOT / "tools" / "dessert.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["dessert_tool"] = mod
    spec.loader.exec_module(mod)
    return mod


def test_the_audit_is_clean():
    assert _tool().check() == []


def _study(tmp_path, sha=""):
    (tmp_path / "PLAN.md").write_text("# plan\n", encoding="utf-8")
    (tmp_path / "study.toml").write_text(f'id = "T1"\n[plan]\nsha256 = "{sha}"\nfrozen = ""\nhistory = []\n', encoding="utf-8")
    (tmp_path / "run.py").write_text("", encoding="utf-8")
    return str(tmp_path / "run.py")


def test_a_run_refuses_an_unfrozen_plan(tmp_path):
    with pytest.raises(SystemExit, match="not frozen"):
        study.open_run(_study(tmp_path))


def test_a_run_refuses_an_altered_plan(tmp_path):
    script = _study(tmp_path)
    h = study.sha256(tmp_path / "PLAN.md")
    (tmp_path / "study.toml").write_text(f'id = "T1"\n[plan]\nsha256 = "{h}"\nfrozen = "x"\nhistory = []\n', encoding="utf-8")
    d, meta = study.open_run(script)
    assert meta["id"] == "T1" and d == tmp_path.resolve()
    (tmp_path / "PLAN.md").write_text("# plan, edited after the freeze\n", encoding="utf-8")
    with pytest.raises(SystemExit, match="changed"):
        study.open_run(script)


def test_hash_ignores_line_endings(tmp_path):
    (tmp_path / "a").write_bytes(b"one\ntwo\n")
    (tmp_path / "b").write_bytes(b"one\r\ntwo\r\n")
    assert study.sha256(tmp_path / "a") == study.sha256(tmp_path / "b")


def test_gate_and_record(tmp_path):
    g = study.Gate("x", 1.0, 0.1)
    assert g.check(1.05) and not study.Gate("y", 1.0, 0.1).check(1.2)
    meta = {"id": "T1", "plan": {"sha256": "abc"}}
    out = study.record(tmp_path, meta, [g], {"n": 1}, "cpu", read=True)
    text = out.read_text(encoding="utf-8")
    assert '"plan_sha256": "abc"' in text and '"all_gates_passed": true' in text


def test_conventions():
    # Khan and Rakshit: (lam_S / 4!) S^4 against the house (lam_S / 4) S^4
    assert cv.from_khan_rakshit(0.239, 0.389) == (0.239, 0.389 / 6)
    # Elias-Miro et al. 2012, complex singlet: their +4 lam_HS^2 in 16 pi^2 beta is, per real component, the house (1/2) lam_hS^2
    # with lam_hS = 2 lam_HS, counted for the two real components: 2 * (1/2) (2 x)^2 = 4 x^2
    x = 0.1
    assert abs(2 * cv.beta_lambda_singlet(cv.from_elias_miro_complex(x, 1.0)[0]) - 4 * x ** 2) < 1e-15
    # the complex singlet's threshold lam_HS^2 / lam_S equals the house lam_hS^2 / (4 lam_S)
    assert abs(cv.threshold(*cv.from_elias_miro_complex(x, 0.3)) - x ** 2 / 0.3) < 1e-15
