"""Study P16: the witness matrix and the expected information of each next step (PLAN.md, frozen).

Run: python studies/P16-witness-matrix/run.py   (uses every CPU thread; a few minutes)
"""
from __future__ import annotations

import json
import math
import os
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from dessert import study  # noqa: E402

HERE = Path(__file__).resolve().parent
HYPS = ["H0", "H2", "H3", "H1-S", "H1-X", "H1-X1", "H1-L", "H1-SM"]
PRIOR = np.array([0.25, 0.25, 0.25] + [0.05] * 5)
N_IN, N_OUT, CHUNK = 40_000, 20_000, 250
SLOPE = 0.006489          # -d lambda(M_Pl)/d M_t per GeV, P7 gate 2
D_OBS = 0.01047           # P7 row A, the D the P15 jumps were computed for
V, ALPHA, MH = 246.22, 1 / 127.95, 125.20
LOG_MI = math.log10(4.04e10)
TODAY = {"mc": (172.60, 0.27), "pole": (172.4, 0.7), "sin": (0.0, 0.108), "T": (0.02, 0.05)}
ACTIONS = {
    "A": [("pole", 0.26)], "B": [("thr", 0.05)], "B2": [("thr", 0.05), ("as", 0.04)], "C1": [("T", 0.02)],
    "C2": [("T", 0.002)], "D1": [("sin", 0.05)], "D2": [("sin", 0.02)], "E": [("axion", None)], "F": [("r", 0.001)],
    "G": [("pole", 0.4)],
}
COST = {"A": "hours", "B": "decades", "B2": "decades", "C1": "years", "C2": "decades", "D1": "years", "D2": "decades",
        "E": "years", "F": "years", "G": "years"}


def jump_table():
    r = json.loads((HERE.parent / "P15-residents" / "results.json").read_text(encoding="utf-8"))["numbers"]["class_T"]
    return {k: (np.log10([p["M"] for p in r[k]]), np.array([p["dlam"] for p in r[k]])) for k in ("S", "Xi", "Xi1")}


JT = None


def sample(k: str, n: int, rng) -> dict:
    """Predictions of every meter for n parameter draws of hypothesis k (PLAN.md sections 1 and 2)."""
    za, zo = rng.standard_normal(n), rng.standard_normal(n)
    c = 170.97 + 0.36 * za + 0.317 * zo
    if k == "H0":
        b, D = rng.normal(0, 0.5, n), np.zeros(n)
    elif k == "H2":
        b, D = rng.uniform(0, 3, n), np.zeros(n)
    else:
        b, D = rng.normal(0, 0.5, n), rng.uniform(0, 0.03, n)
    pole = c + D / SLOPE
    p = {"mc": pole + b, "pole": pole, "thr": pole, "as": 0.36 * za, "sin": np.zeros(n), "T": np.zeros(n),
         "r": np.zeros(n), "axion": np.full(n, 0.001), "D": D}
    if k in ("H1-S", "H1-X", "H1-X1"):
        lm = rng.uniform(3, LOG_MI, n)
        M = 10 ** lm
        x, y = JT[{"H1-S": "S", "H1-X": "Xi", "H1-X1": "Xi1"}[k]]
        dl = np.interp(lm, x, y) * D / D_OBS
        if k == "H1-S":
            p["sin"] = np.sqrt(2 * dl * V ** 2 / (M ** 2 - MH ** 2))
        elif k == "H1-X":
            p["T"] = 2 * dl * V ** 2 / (ALPHA * M ** 2)
        else:
            p["T"] = -dl * V ** 2 / (ALPHA * M ** 2)
        p["logM"] = lm
    if k == "H1-SM":
        p["r"] = rng.uniform(0.004, 0.01, n)
        p["axion"] = np.full(n, 0.8)
    return p


def loglik_today(p: dict) -> np.ndarray:
    return sum(-0.5 * ((p[m] - v) / s) ** 2 - math.log(s * math.sqrt(2 * math.pi)) for m, (v, s) in TODAY.items())


def lse(a, axis):
    m = np.max(a, axis=axis, keepdims=True)
    return np.squeeze(m, axis) + np.log(np.sum(np.exp(a - m), axis=axis))


def pools(seed: int):
    """Inner pools: N_IN draws per hypothesis with normalised log weights under today's data; today's log evidence."""
    rng = np.random.default_rng(seed)
    inner, logZ = {}, {}
    for k in HYPS:
        p = sample(k, N_IN, rng)
        lw = loglik_today(p)
        logZ[k] = float(lse(lw, 0) - math.log(N_IN))
        p["lw"] = lw - lse(lw, 0)
        inner[k] = p
    return inner, logZ


def posterior_today(logZ):
    lp = np.log(PRIOR) + np.array([logZ[k] for k in HYPS])
    return np.exp(lp - lse(lp, 0))


def obs_loglik(y: dict, p: dict, action) -> np.ndarray:
    """log P(y | theta) for outer observations y (shape (m,)) against inner draws p (shape (n,)) -> (m, n)."""
    out = 0.0
    for meter, s in action:
        if meter == "axion":
            q = p["axion"][None, :]
            out = out + np.where(y[meter][:, None] > 0.5, np.log(q), np.log1p(-q))
        else:
            out = out + (-0.5 * ((y[meter][:, None] - p[meter][None, :]) / s) ** 2 - math.log(s * math.sqrt(2 * math.pi)))
    return out


def eig(task):
    """Expected information gain (bits) of one action, with the inner and outer pools of one seed."""
    name, action, seed = task
    global JT
    JT = jump_table()
    inner, logZ = pools(seed)
    P = posterior_today(logZ)
    rng = np.random.default_rng(seed + 1000)
    ks = rng.choice(len(HYPS), N_OUT, p=P)
    gain, post_true = np.empty(N_OUT), np.empty(N_OUT)
    for ki, k in enumerate(HYPS):
        idx = np.flatnonzero(ks == ki)
        if not len(idx):
            continue
        fresh = sample(k, max(4 * len(idx), 1000), rng)
        w = np.exp(loglik_today(fresh) - lse(loglik_today(fresh), 0))
        pick = rng.choice(len(w), len(idx), p=w)
        if action == "oracle":
            gain[idx] = -math.log2(P[ki])
            post_true[idx] = 1.0
            continue
        y = {}
        for meter, s in action:
            mu = fresh[meter][pick]
            y[meter] = (rng.random(len(idx)) < mu).astype(float) if meter == "axion" else mu + s * rng.standard_normal(len(idx))
        for c0 in range(0, len(idx), CHUNK):
            sl = slice(c0, c0 + CHUNK)
            yc = {m: v[sl] for m, v in y.items()}
            lpk = np.stack([lse(inner[k2]["lw"][None, :] + obs_loglik(yc, inner[k2], action), 1) for k2 in HYPS], 1)
            lpost = np.log(P)[None, :] + lpk
            lpost = lpost - lse(lpost, 1)[:, None]
            gain[idx[sl]] = (lpost[:, ki] - math.log(P[ki])) / math.log(2)
            post_true[idx[sl]] = np.exp(lpost[:, ki])
    return name, seed, float(gain.mean()), float(gain.std() / math.sqrt(N_OUT)), float(post_true.mean())


def matrix(seed: int):
    """The witness matrix: for each hypothesis, today's weighted median and 16 to 84 % of each meter."""
    global JT
    JT = jump_table()
    inner, logZ = pools(seed)
    out = {}
    for k in HYPS:
        p, w = inner[k], np.exp(inner[k]["lw"])
        row = {}
        for m in ("mc", "pole", "D", "sin", "T", "r", "axion", "logM"):
            if m not in p:
                continue
            o = np.argsort(p[m]); cw = np.cumsum(w[o])
            row[m] = [float(p[m][o][np.searchsorted(cw, q)]) for q in (0.16, 0.5, 0.84)]
        row["ess"] = float(1 / np.sum(w ** 2))
        out[k] = row
    return out, logZ


def main():
    d, meta = study.open_run(__file__)
    global JT
    JT = jump_table()
    lines = []

    def say(s=""):
        print(s)
        lines.append(s)

    tasks = [("oracle", "oracle", s) for s in (1, 2)] + [("noise", [("pole", 1e6)], 1)]
    tasks += [(n, a, s) for n, a in ACTIONS.items() for s in (1, 2)]
    with Pool(min(len(tasks), os.cpu_count() or 1)) as pool:
        res = pool.map(eig, tasks)
    R = {(n, s): (g, e, pt) for n, s, g, e, pt in res}
    W, logZ = matrix(1)
    P = posterior_today(logZ)
    H = float(-(P * np.log2(P)).sum())

    gates = [study.Gate(g["name"], g["target"], g["tolerance"]) for g in meta["gate"]]
    gates[0].check(R[("oracle", 1)][0] - H)
    gates[1].check(R[("noise", 1)][0])
    say(f"P16: witness matrix and expected information; {N_IN} inner draws per hypothesis, {N_OUT} outer draws, "
        f"{len(tasks)} tasks on {os.cpu_count()} threads")
    for g in gates:
        say(g.line())
    say()
    say("today's posterior (data: mc, pole, sin, T)")
    bits0 = {k: (logZ[k] - logZ["H0"]) / math.log(2) for k in HYPS}
    for i, k in enumerate(HYPS):
        say(f"   {k:6s} prior {PRIOR[i]:.3f}  posterior {P[i]:.4f}  Bayes factor against H0 {bits0[k]:+.2f} bits")
    say(f"   entropy of the label today: {H:.3f} bits")
    say()
    say("witness matrix (today-weighted 16 / 50 / 84 %)")
    for k in HYPS:
        say(f"   {k}: " + "; ".join(f"{m} {v[1]:.4g} [{v[0]:.3g}, {v[2]:.3g}]" for m, v in W[k].items() if m != "ess")
            + f"; effective draws {W[k]['ess']:.0f}")
    say()
    say("expected information gain by action (seed 1, seed 2), and the expected posterior of the true hypothesis")
    table, converged = {}, True
    for n in ACTIONS:
        g1, e1, p1 = R[(n, 1)]; g2, e2, _ = R[(n, 2)]
        ok = abs(g1 - g2) < 0.03
        converged &= ok
        table[n] = {"meters": ACTIONS[n], "cost": COST[n], "eig_bits": g1, "eig_bits_seed2": g2, "mc_error": e1,
                    "expected_posterior_of_truth": p1, "converged": bool(ok)}
        say(f"   {n:3s} {str(ACTIONS[n]):34s} {COST[n]:8s} EIG {g1:.3f} ({g2:.3f}) +- {e1:.3f} bits; "
            f"E[P(true)] {p1:.3f}" + ("" if ok else "  NOT CONVERGED"))
    order = sorted(table, key=lambda n: -table[n]["eig_bits"])
    say()
    say("order by EIG: " + ", ".join(f"{n} ({table[n]['eig_bits']:.2f}, {COST[n]})" for n in order))
    cheap = [n for n in order if COST[n] != "decades"]
    say("cheapest-first among those within 0.1 bit of the best affordable: "
        + ", ".join(n for n in cheap if table[n]["eig_bits"] >= table[cheap[0]]["eig_bits"] - 0.1))
    passed = all(g.passed for g in gates)
    say(f"all gates passed: {passed}; converged: {converged}; may be read: {passed and converged}")
    (d / "output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    study.record(d, meta, gates, {"posterior_today": dict(zip(HYPS, map(float, P))), "bits_vs_H0": bits0,
                                  "entropy_today": H, "witness_matrix": W, "actions": table, "order": order},
                 f"cpu float64 (numpy), {os.cpu_count()} processes", passed and converged)


if __name__ == "__main__":
    main()
