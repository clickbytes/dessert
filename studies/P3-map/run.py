"""Study P3: maps of the transfer D for four residents (PLAN.md, frozen). Run: python studies/P3-map/run.py"""
from __future__ import annotations

import csv
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from dessert import conventions, engine, extended, lifetime, matching, study  # noqa: E402

D, META = study.open_run(__file__)
ROOT = D.parents[1]
IN = (172.60, 125.20, 0.1180, 80.3692)
MT = IN[0]
X0 = matching.start(*IN)
B, B2, DOBS, SDOBS = 0.0019, 0.0008, 0.0105, 0.0030
STEPS = 2000
FOURPI = 4 * math.pi
lines = []


def say(s=""):
    print(s)
    lines.append(s)


def lam_pl(n, steps=STEPS, **kw):
    with np.errstate(all="ignore"):
        r = extended.run(np.repeat(X0, n, axis=0), MT, engine.MPL, steps=steps, **kw)
    x = r["x"]
    pert = np.all(np.isfinite(x), axis=1) & (np.abs(x[:, 4:7]).max(axis=1) <= FOURPI) & np.isfinite(r["lam_min"])
    return x[:, 4], pert


LSM = float(lam_pl(1)[0][0])
with np.errstate(all="ignore"):
    s = (float(extended.run(matching.start(MT + 1, *IN[1:]), MT + 1, engine.MPL, steps=STEPS)["x"][0, 4])
         - float(extended.run(matching.start(MT - 1, *IN[1:]), MT - 1, engine.MPL, steps=STEPS)["x"][0, 4])) / 2
say(f"P3: maps of D, inputs {IN}, lambda_SM(M_Pl) = {LSM:.6f}, slope {s:.6f} per GeV, {STEPS} steps")


def grid(name, a, b, kwf, an, bn, alog=True, blog=False):
    A, Bb = np.meshgrid(a, b, indexing="ij")
    A, Bb = A.ravel(), Bb.ravel()
    lam, pert = lam_pl(len(A), **kwf(A, Bb))
    Dv = lam - LSM
    idx = np.arange(0, len(A), 7)
    lam4, _ = lam_pl(len(idx), steps=2 * STEPS, **kwf(A[idx], Bb[idx]))
    dif = np.abs((lam4 - LSM) - Dv[idx])[pert[idx]]
    conv = bool(np.all(dif < 0.01 * B2)) if len(dif) else True
    with open(ROOT / "data" / f"P3-{name}.csv", "w", newline="\n", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow([an, bn, "D", "dMt_GeV", "perturbative"])
        for i in range(len(A)):
            w.writerow([f"{A[i]:.6g}", f"{Bb[i]:.6g}", f"{Dv[i]:.6g}", f"{Dv[i] / abs(s):.5g}", int(pert[i])])
    Dm = np.where(pert, Dv, np.nan).reshape(len(a), len(b))
    fig, ax = plt.subplots(figsize=(6.4, 4.8))
    xa = np.log10(a) if alog else a
    xb = np.log10(b) if blog else b
    lim = 0.03
    im = ax.pcolormesh(xa, xb, np.clip(Dm.T, -lim, lim), cmap="RdBu_r", vmin=-lim, vmax=lim, shading="nearest")
    fig.colorbar(im, ax=ax, label="D = λ(M_Pl) − λ_SM(M_Pl)")
    ax.contour(xa, xb, Dm.T, levels=[-B, B], colors="k", linewidths=1.0)
    ax.contour(xa, xb, Dm.T, levels=[-B2, B2], colors="k", linewidths=0.6, linestyles="dotted")
    ax.contourf(xa, xb, Dm.T, levels=[DOBS - SDOBS, DOBS + SDOBS], colors="none", hatches=["///"])
    ax.contour(xa, xb, Dm.T, levels=[DOBS], colors="darkgreen", linewidths=1.5)
    ax.set_xlabel(("log10 " if alog else "") + an)
    ax.set_ylabel(("log10 " if blog else "") + bn)
    ax.set_title(f"P3 {name}: solid |D| = 0.0019, dotted 0.0008, green D_obs, hatched ±1σ")
    ax.title.set_fontsize(8)
    fig.tight_layout()
    fig.savefig(D / f"fig-{name}.png", dpi=130)
    plt.close(fig)
    say(f"   {name}: {len(A)} points, {int((~pert).sum())} non-perturbative, converged {conv}")
    return Dm, conv


summary, conv_all = {}, True
# G1 singlet without vacuum value
m1, k1 = np.logspace(2, 18, 49), np.linspace(0, 1.2, 49)
D1, c = grid("G1-singlet-Z2", m1, k1, lambda A, Bb: dict(M_S=A, lam_hS=Bb, lam_s=0.1), "M_S (GeV)", "lam_hS")
conv_all &= c
# G2 singlet with vacuum value: running plus the jump at M_S
m2, k2 = np.logspace(3, 18, 46), np.linspace(0, 0.3, 46)
D2, c = grid("G2-singlet-vev", m2, k2, lambda A, Bb: dict(M_S=A, lam_hS=Bb, lam_s=0.1, M_J=A,
                                                          dlam=conventions.threshold(Bb, 0.1)), "M_S (GeV)", "lam_hS")
conv_all &= c
# G3 neutrinos, N = 1 and 3
m3, n3 = np.logspace(8, 15, 57), np.logspace(-2, -1, 19)
D3 = {}
for N in (1, 3):
    D3[N], c = grid(f"G3-neutrinos-N{N}", m3, n3, lambda A, Bb, N=N: dict(M_N=A, yn2=extended.yn2_from_mnu(Bb, A), ngen=N),
                    "M_N (GeV)", "m_nu (eV)", blog=True)
    conv_all &= c
# G4 jump
m4, d4 = np.logspace(3, 18, 31), np.linspace(-0.02, 0.02, 41)
D4, c = grid("G4-jump", m4, d4, lambda A, Bb: dict(M_J=A, dlam=Bb), "M_J (GeV)", "delta lambda")
conv_all &= c


def band(Dm, a, b):
    out = {}
    for i, m in enumerate(a):
        sel = b[(Dm[i] >= DOBS - SDOBS) & (Dm[i] <= DOBS + SDOBS)]
        if len(sel):
            out[f"{m:.3g}"] = [float(sel.min()), float(sel.max())]
    return out


summary["G1_band_lam_hS_by_M_S"] = band(D1, m1, k1)
summary["G2_band_lam_hS_by_M_S"] = band(D2, m2, k2)
summary["G4_band_dlam_by_M_J"] = band(D4, m4, d4)
for N in (1, 3):
    first = {}
    for j, mn in enumerate(n3):
        over = np.where(np.abs(D3[N][:, j]) > B)[0]
        first[f"{mn:.3g}"] = float(m3[over[0]]) if len(over) else None
    summary[f"G3_N{N}_first_M_N_with_absD_above_B_by_m_nu"] = first
summary["G3_D_range"] = {N: [float(np.nanmin(D3[N])), float(np.nanmax(D3[N]))] for N in (1, 3)}

# gates
g = [study.Gate(x["name"], x["target"], x["tolerance"]) for x in META["gate"]]
g[0].check(float(np.nanmax(np.abs(D1[:, 0]))))
KR = np.array([[5 / 3 * 0.358725 ** 2, 0.648184 ** 2, 1.16449 ** 2, 0.935644 ** 2, 0.126971]])
g[1].check(float(extended.run(KR, 173.1, 1.2e19, steps=STEPS, M_S=620.0, lam_hS=0.185, lam_s=1 / 6)["x"][0, 4]))
g[2].check(lifetime.seesaw_bound(matching.start(173.34, 125.15, 0.1184, 80.384), 173.34, engine.MPL, 0.05, ngen=3,
                                 steps=STEPS, it=30))
say()
for x in g:
    say(x.line())
say()
for k, v in summary.items():
    say(f"   {k}: {v}")
passed = all(x.passed for x in g)
say(f"all gates passed: {passed}; converged: {conv_all}; may be read: {passed and conv_all}")
(D / "output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
study.record(D, META, g, {"lambda_SM_MPl": LSM, "slope_per_GeV": s, "summary": summary}, "cpu float64 (numpy)",
             passed and conv_all)
