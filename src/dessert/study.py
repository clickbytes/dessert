"""Helpers that tie a run to its frozen plan (FRAMEWORK.md, rules 2 and 3).

A run script calls `open_run(__file__)` first: it refuses to continue unless PLAN.md is frozen and unchanged.
It ends with `record(...)`: results.json carries the plan's hash, the gates and the numbers.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import tomllib
from datetime import date
from pathlib import Path


def sha256(path: Path) -> str:
    """Hash of a text file with line endings normalised, so that Windows and Unix checkouts agree."""
    return hashlib.sha256(Path(path).read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def load(study_dir: Path) -> dict:
    return tomllib.loads((Path(study_dir) / "study.toml").read_text(encoding="utf-8"))


def open_run(script: str) -> tuple[Path, dict]:
    """Return (study directory, study metadata); raise if the plan is not frozen or has changed since."""
    d = Path(script).resolve().parent
    meta = load(d)
    frozen = meta.get("plan", {}).get("sha256", "")
    if not frozen:
        raise SystemExit(f"{meta['id']}: the plan is not frozen. Run: python tools/dessert.py freeze {meta['id']}")
    if sha256(d / "PLAN.md") != frozen:
        raise SystemExit(f"{meta['id']}: PLAN.md has changed since it was frozen. Amend it (append a dated section) and freeze again.")
    return d, meta


class Gate:
    """One gate: a named number that must land within a tolerance of a target fixed in the plan."""

    def __init__(self, name: str, target: float, tolerance: float):
        self.name, self.target, self.tolerance = name, float(target), float(tolerance)
        self.value, self.passed = None, None

    def check(self, value: float) -> bool:
        self.value = float(value)
        self.passed = abs(self.value - self.target) <= self.tolerance
        return self.passed

    def as_dict(self) -> dict:
        return {"name": self.name, "target": self.target, "tolerance": self.tolerance, "value": self.value, "passed": self.passed}

    def line(self) -> str:
        return (f"   {'PASS' if self.passed else 'FAIL'}  {self.name}: {self.value:.6g} "
                f"(target {self.target:.6g} +- {self.tolerance:.2g})")


def record(study_dir: Path, meta: dict, gates: list[Gate], numbers: dict, device: str, read: bool) -> Path:
    """Write results.json. `read` is False when a gate failed: the numbers are then stored but must not be used."""
    try:
        head = subprocess.run(["git", "-c", "safe.directory=*", "rev-parse", "HEAD"], cwd=study_dir, capture_output=True,
                              text=True).stdout.strip()
    except OSError:
        head = ""
    out = {"study": meta["id"], "plan_sha256": meta["plan"]["sha256"], "date": date.today().isoformat(),
           "code_commit": head, "device": device, "gates": [g.as_dict() for g in gates],
           "all_gates_passed": all(g.passed for g in gates), "read": bool(read), "numbers": numbers}
    path = Path(study_dir) / "results.json"
    path.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    log_run(study_dir, out)
    return path


def log_run(study_dir: Path, out: dict) -> None:
    """Append one line to programme/runs.jsonl (decision 0016): every run leaves a trace, a failed one too.

    Only a study inside this repository is logged; a temporary test study is not."""
    root = Path(__file__).resolve().parents[2]
    try:
        rel = Path(study_dir).resolve().relative_to(root / "studies").as_posix()
    except ValueError:
        return
    line = {"study": out["study"], "folder": f"studies/{rel}", "date": out["date"], "plan_sha256": out["plan_sha256"],
            "code_commit": out["code_commit"], "device": out["device"],
            "gates": f"{sum(bool(g['passed']) for g in out['gates'])} of {len(out['gates'])}", "read": out["read"]}
    reg = root / "programme" / "runs.jsonl"
    reg.parent.mkdir(exist_ok=True)
    with reg.open("a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(line, ensure_ascii=False) + "\n")
