"""Study P18: space A, point conditions among the five couplings with the top mass hidden (PLAN.md, frozen).

Run: python studies/P18-point-conditions/run.py   (all CPU threads)
Writes output.txt, results.json and predictions.csv (every invariant prediction of the grammar).
"""
from __future__ import annotations

import csv
import itertools
import math
import os
import sys
from fractions import Fraction as Fr
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from dessert import engine, matching, study  # noqa: E402

MT = np.arange(16000, 18501, 2) / 100.0            # 1251 hidden top masses, GeV
WIN = np.logspace(17, math.log10(engine.MPL), 40)   # the window
W, DGRID = 0.27, 0.02
HALF = int(round(W / DGRID))                        # 13 or 14 cells; see widen()
MH, AS, MW = 125.20, 0.1180, 80.3692
SMH, SAS, SMW = 0.11, 0.0009, 0.0133
NAMES = ["g1^2", "g2^2", "g3^2", "yt^2", "lambda"]
MONO = [(i,) for i in range(5)] + [(i, k) for i in range(5) for k in range(i, 5)]
MAGS = [Fr(1), Fr(2), Fr(3), Fr(4), Fr(6), Fr(7), Fr(1, 2), Fr(1, 3), Fr(3, 4), Fr(4, 3), Fr(3, 8), Fr(3, 16), Fr(19, 6),
        Fr(41, 10)]
RATIOS = sorted({a / b for a in MAGS for b in MAGS})
RATIOS = [-r for r in reversed(RATIOS)] + RATIOS    # 234 signed
PAIRS = list(itertools.combinations(range(len(MONO)), 2))
CANDS = [(j, None, None) for j in range(len(MONO))] + [(a, b, r) for a, b in PAIRS for r in RATIOS]


def mono_name(j):
    return "*".join(NAMES[i] for i in MONO[j])


def cand_name(c):
    a, b, r = c
    return f"{mono_name(a)} = 0" if b is None else f"{mono_name(a)} + ({r}) {mono_name(b)} = 0"


def trajectories(Mt, Mh, a3, MW_, dlam=0.0, dyt=0.0, s1=800, s2=4):
    """x at the 40 window scales, shape (n, 40, 5)."""
    Mt = np.asarray(Mt, dtype=float)
    x = engine.run(matching.start(Mt, Mh, a3, MW_, dlam, dyt), Mt, mu1=WIN[0], steps=s1, device="cpu")["x"]
    out = np.empty((len(Mt), len(WIN), 5))
    out[:, 0] = x
    for i in range(1, len(WIN)):
        x = engine.run(x, WIN[i - 1], WIN[i], steps=s2, device="cpu")["x"]
        out[:, i] = x
    return out


def monomials(X):
    """(..., 5) -> (..., 20)."""
    return np.stack([np.prod(X[..., list(m)], axis=-1) for m in MONO], axis=-1)


def F_of(c, M):
    """The relation of candidate c on monomials M (..., 20)."""
    a, b, r = c
    return M[..., a] if b is None else M[..., a] + float(r) * M[..., b]


def roots(F):
    """Sign-change cells along the last axis (grid of MT) and the interpolated root in each cell (NaN where none)."""
    f0, f1 = F[..., :-1], F[..., 1:]
    ch = np.isfinite(f0) & np.isfinite(f1) & (f0 * f1 <= 0) & ~((f0 == 0) & (f1 == 0))
    with np.errstate(divide="ignore", invalid="ignore"):
        pos = MT[:-1] + DGRID * f0 / (f0 - f1)
    return ch, np.where(ch, pos, np.nan)


def widen(ch):
    """A cell is kept if a root lies within W of it: cumulative-sum dilation by HALF cells on each side."""
    cs = np.concatenate([np.zeros(ch.shape[:-1] + (1,)), np.cumsum(ch, axis=-1)], axis=-1)
    n = ch.shape[-1]
    lo = np.clip(np.arange(n) - HALF, 0, n)
    hi = np.clip(np.arange(n) + HALF + 1, 0, n)
    return (cs[..., hi] - cs[..., lo]) > 0


def refine(pos_c, mid):
    """pos_c: (40, cells) roots of one candidate; the root nearest to mid at each scale -> (median, drift)."""
    d = np.abs(pos_c - mid)
    d = np.where(np.isfinite(d), d, np.inf)
    k = np.argmin(d, axis=1)
    near = pos_c[np.arange(pos_c.shape[0]), k]
    if not np.all(np.isfinite(near)) or np.max(np.abs(near - mid)) > 2 * W:
        return None
    return float(np.median(near)), float(near.max() - near.min())


M0 = None


def _init(M):
    global M0
    M0 = M


def search(block):
    """Invariant predictions of the candidates with indices in block: list of (index, prediction, drift)."""
    idx = list(block)
    F = np.stack([F_of(CANDS[i], M0) for i in idx])            # (c, 1251, 40)
    F = np.transpose(F, (0, 2, 1))                               # (c, 40, 1251)
    ch, pos = roots(F)
    inv = np.all(widen(ch), axis=1)                              # (c, 1250)
    out = []
    for ci in np.flatnonzero(inv.any(axis=1)):
        row = inv[ci].astype(np.int8)
        edges = np.flatnonzero(np.diff(np.concatenate([[0], row, [0]])))
        for s, e in zip(edges[::2], edges[1::2]):
            mid = MT[(s + e - 1) // 2] + DGRID / 2
            r = refine(pos[ci], mid)
            if r is not None:
                out.append((idx[ci], r[0], r[1]))
    return out


def coverage(preds, lo=160.0, hi=185.0, half=2 * W):
    iv = sorted((max(lo, p - half), min(hi, p + half)) for p in preds if hi + half > p > lo - half)
    tot, cur = 0.0, None
    for a, b in iv:
        if cur is None or a > cur[1]:
            if cur:
                tot += cur[1] - cur[0]
            cur = [a, b]
        else:
            cur[1] = max(cur[1], b)
    if cur:
        tot += cur[1] - cur[0]
    return tot / (hi - lo)


def main():
    d, meta = study.open_run(__file__)
    lines = []

    def say(s=""):
        print(s)
        lines.append(s)

    nproc = os.cpu_count() or 1
    say(f"P18: space A, two-term relations, top mass hidden on {len(MT)} grid points; {len(CANDS)} candidates; "
        f"{nproc} processes; CPU float64")
    X = trajectories(MT, MH, AS, MW)
    M = monomials(X)                                              # (1251, 40, 20)
    blocks = [range(i, min(i + 64, len(CANDS))) for i in range(0, len(CANDS), 64)]
    with Pool(nproc, initializer=_init, initargs=(M,)) as pool:
        found = [x for part in pool.map(search, blocks) for x in part]
    preds = [p for _, p, _ in found]

    # convergence: doubled steps, the same candidates
    M2 = monomials(trajectories(MT, MH, AS, MW, s1=1600, s2=8))
    _init(M2)
    moved = 0.0
    for i, p, _ in found:
        F = np.transpose(F_of(CANDS[i], M2), (1, 0))[None]
        _, pos = roots(F)
        r = refine(pos[0], p)
        moved = max(moved, abs(r[0] - p) if r else float("inf"))
    converged = moved < 0.02

    # gates
    g = [study.Gate(x["name"], x["target"], x["tolerance"]) for x in meta["gate"]]
    lam_idx = 4
    g[0].check(1.0 if any(i == lam_idx for i, _, _ in found) else 0.0)
    _, pos = roots(M[:, -1, lam_idx][None])
    g[1].check(float(np.nanmin(pos)) if np.isfinite(pos).any() else float("nan"))
    cov = coverage(preds)
    rng = np.random.default_rng(1018)
    fake = rng.uniform(160, 185, 1000)
    P = np.array(sorted(preds))
    hit_rate = float(np.mean([np.any(np.abs(P - t) < 2 * W) for t in fake])) if len(P) else 0.0
    g[2].check(hit_rate - cov)
    for gg in g:
        say(gg.line())
    say(f"convergence: largest move of a prediction with doubled steps {moved:.4f} GeV (criterion 0.02): {converged}")

    # errors of the predictions near the measured mass
    near = [(i, p, dr) for i, p, dr in found if abs(p - 172.60) < 3.0]
    rng2 = np.random.default_rng(18)
    nd = 100
    dr_ = dict(Mh=MH + SMH * rng2.standard_normal(nd), a3=AS + SAS * rng2.standard_normal(nd),
               MW_=MW + SMW * rng2.standard_normal(nd), dlam=matching.DLAM_TH * rng2.standard_normal(nd),
               dyt=matching.DYT_TH * rng2.standard_normal(nd))
    sig = {}
    if near:
        args = {k: np.repeat(v, len(MT)) for k, v in dr_.items()}
        Xd = trajectories(np.tile(MT, nd), args["Mh"], args["a3"], args["MW_"], args["dlam"], args["dyt"])
        Xd = Xd.reshape(nd, len(MT), len(WIN), 5)
        vals = {(i, p): [] for i, p, _ in near}
        for k in range(nd):
            Mk = monomials(Xd[k])
            for i, p, _ in near:
                _, pos = roots(np.transpose(F_of(CANDS[i], Mk), (1, 0))[None])
                r = refine(pos[0], p)
                if r:
                    vals[(i, p)].append(r[0])
        sig = {key: (float(np.std(v)) if len(v) > 10 else float("nan")) for key, v in vals.items()}

    n_inv = len({round(p / DGRID) for p in preds})
    say()
    say(f"invariant predictions: {len(found)} from {len({i for i, _, _ in found})} candidates; distinct (0.02 GeV): {n_inv}")
    say(f"coverage of [160, 185] GeV within 2 x 0.27 GeV: {cov:.4f}; fake universes: hit rate {hit_rate:.3f}")
    lam_preds = [(p, dr) for i, p, dr in found if i == lam_idx]
    say("lambda = 0: " + "; ".join(f"prediction {p:.3f} GeV, drift over the window {dr:.3f} GeV" for p, dr in lam_preds))

    hits = []
    for (i, p), s in sig.items():
        for label, (mt, smt) in (("A", (172.60, 0.27)), ("C", (172.81, 0.26))):
            st = math.hypot(smt, s) if math.isfinite(s) else smt
            if abs(p - mt) < 2 * st:
                b = math.log2(25 * math.exp(-0.5 * ((p - mt) / st) ** 2) / (st * math.sqrt(2 * math.pi)))
                hits.append({"row": label, "relation": cand_name(CANDS[i]), "prediction": p, "sigma_p": s, "sigma_tot": st,
                             "bits": b, "bits_after_trials": b - math.log2(max(n_inv, 1))})
    hits.sort(key=lambda h: -h["bits"])
    say(f"hits against row A: {sum(h['row'] == 'A' for h in hits)}; against row C: {sum(h['row'] == 'C' for h in hits)}; "
        f"trial penalty log2 N_inv = {math.log2(max(n_inv, 1)):.2f} bits")
    for h in hits[:25]:
        say(f"   [{h['row']}] {h['relation']:45s} M_t {h['prediction']:.3f} +- {h['sigma_p']:.3f}  bits {h['bits']:+.2f}  "
            f"after trials {h['bits_after_trials']:+.2f}")
    best = max((h["bits_after_trials"] for h in hits), default=float("-inf"))
    if best >= 10 and cov < 0.001:
        verdict = "CLAIM candidate: stop for the owner (decision 0016)"
    elif cov > 0.05:
        verdict = ("coverage > 0.05: the grammar predicts too many top masses for a hit to mean anything; "
                   "space A at two terms cannot single out the top mass; three terms are not run")
    else:
        verdict = "coverage <= 0.05 and no claim: hits are leads; a three-term run needs its own plan"
    say()
    say("decision rule: " + verdict)
    passed = all(x.passed for x in g)
    say(f"all gates passed: {passed}; converged: {converged}; may be read: {passed and converged}")

    with open(d / "predictions.csv", "w", newline="", encoding="utf-8") as f:
        wr = csv.writer(f)
        wr.writerow(["candidate", "relation", "prediction_GeV", "drift_GeV", "sigma_p_GeV"])
        for i, p, dr in sorted(found, key=lambda t: t[1]):
            wr.writerow([i, cand_name(CANDS[i]), f"{p:.4f}", f"{dr:.4f}",
                         f"{sig[(i, p)]:.4f}" if (i, p) in sig and math.isfinite(sig[(i, p)]) else ""])
    (d / "output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    study.record(d, meta, g, {"n_candidates": len(CANDS), "n_invariant_predictions": len(found), "n_distinct": n_inv,
                              "coverage": cov, "fake_hit_rate": hit_rate, "lambda_zero": lam_preds, "hits": hits,
                              "max_prediction_move_GeV": moved, "verdict": verdict},
                 f"cpu float64 (numpy), {nproc} processes", passed and converged)


if __name__ == "__main__":
    main()
