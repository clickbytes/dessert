"""P14: which decoder hides the 1.6 GeV? Runs the computed branches of PLAN.md (S2.1, S2.1.2, S2.2, S2.3.1, S3.1, S3.2, S4.1).

Instrument: SEED iteration-134 running (rge134.py) and its input map start() (crit134.py), copied below.
Usage: python run.py [--seed PATH_TO_SEED]   (default: $SEED_REPO or ../../../SEED)
"""
import argparse, json, math, os, sys
import numpy as np

ap = argparse.ArgumentParser(); ap.add_argument("--seed", default=os.environ.get("SEED_REPO", os.path.join(os.path.dirname(__file__), "..", "..", "..", "SEED")))
args, _ = ap.parse_known_args()
sys.path.insert(0, os.path.join(args.seed, "experiments", "2026-12-07-iter134"))
import rge134 as r  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "src"))
from dessert import study  # noqa: E402

STUDY_DIR, META = study.open_run(__file__)   # refuses to run unless PLAN.md is frozen and unchanged

MU0, MPL, MPLR, V = 173.34, 1.22e19, 2.435e18, 246.22
B = 0.0019
K = 1 / (16 * math.pi ** 2)
NSEG, SUB = 400, 10
LNMU = np.linspace(math.log(MU0), math.log(MPL), NSEG + 1)
out = {}


def start(Mt, Mh, a3=0.1180):
    """crit134.start: couplings at 173.34 GeV; y_t scales with M_t, lambda with M_h^2, alpha_s shifts y_t and g3."""
    Mt, Mh = np.broadcast_arrays(np.asarray(Mt, float), np.asarray(Mh, float))
    lam = 0.12604 * (Mh / 125.15) ** 2
    yt = 0.93690 * (Mt / 173.34) - 0.00042 * (a3 - 0.1184) / 0.0007
    g3 = 1.1666 + 0.00314 * (a3 - 0.1184) / 0.0007
    one = np.ones_like(Mt)
    return np.array([(math.sqrt(5 / 3) * 0.35830) ** 2 * one, 0.64779 ** 2 * one, g3 ** 2 * one, yt ** 2, lam])


def profiles(x0, extra=None):
    """Vectorised RK4 in t = ln mu^2 over the grid LNMU; returns states (NSEG+1, 5, N). extra(x, mu) adds to beta."""
    x = np.array(x0, float).reshape(5, -1); res = [x.copy()]
    for a, b in zip(LNMU[:-1], LNMU[1:]):
        h = 2 * (b - a) / SUB; mu = math.exp(a)
        f = (lambda y, m: r.beta(y) + (extra(y, m) if extra else 0))
        for k in range(SUB):
            m = math.exp(a + (k + 0.5) * (b - a) / SUB)
            k1 = f(x, m); k2 = f(x + h / 2 * k1, m); k3 = f(x + h / 2 * k2, m); k4 = f(x + h * k3, m)
            x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        res.append(x.copy())
    return np.array(res)


def root(xs, ys):
    """First zero crossing of ys(xs) by linear interpolation (xs increasing); nan if none."""
    s = np.sign(ys); i = np.where(np.diff(s) != 0)[0]
    if len(i) == 0: return float("nan")
    i = i[0]; return float(xs[i] - ys[i] * (xs[i + 1] - xs[i]) / (ys[i + 1] - ys[i]))


def lam_eff(P):
    """One-loop effective quartic at mu = phi (Landau gauge, top, W, Z; PLAN S4.1)."""
    g1s, g2s, g3s, ys, lam = P[:, 0], P[:, 1], P[:, 2], P[:, 3], P[:, 4]
    gys = 0.6 * g1s; gz = g2s + gys
    return lam + K * (3 / 8 * g2s ** 2 * (np.log(g2s / 4) - 5 / 6) + 3 / 16 * gz ** 2 * (np.log(gz / 4) - 5 / 6) - 3 * ys ** 2 * (np.log(ys / 2) - 1.5))


L10 = LNMU / math.log(10)
# ---- G0 and the measured profile
P0 = profiles(start(172.57, 125.20))[:, :, 0]
lam0 = P0[:, 4]
g0 = lam0[-1]; out["G0_lambda_MPL"] = g0
GATE = study.Gate("lambda(M_Pl) at the measured point (M_t 172.57, M_h 125.20, alpha_s 0.1180)", -0.0106, 0.0001)
GATE.check(float(g0))
print(f"G0 lambda(M_Pl) at measured point = {g0:+.5f} (target -0.0106 +- 0.0001): {'passed' if abs(g0 + 0.0106) <= 1e-4 else 'FAILED'}")
mu_cross = 10 ** root(L10, lam0); imin = lam0.argmin()
out.update(mu_instability=mu_cross, lam_min=float(lam0[imin]), mu_min=float(10 ** L10[imin]))
print(f"measured: lambda = 0 at {mu_cross:.3e} GeV; min lambda = {lam0[imin]:+.5f} at {10**L10[imin]:.2e} GeV")

# ---- top-mass grid (S3.1, tangency, endpoint, S4.1)
MT = np.arange(168.0, 176.0001, 0.02)
PG = profiles(start(MT, 125.20 * np.ones_like(MT)))          # (401, 5, n)
LAM = PG[:, 4, :]
mt_end = root(MT, LAM[-1]); mt_tan = root(MT, LAM.min(axis=0))
LE = np.stack([lam_eff(PG[:, :, j]) for j in range(len(MT))], axis=1)
mt_tan_eff = root(MT, LE.min(axis=0)); mt_end_eff = root(MT, LE[-1])
out.update(mt_endpoint=mt_end, mt_tangency=mt_tan, mt_tangency_eff=mt_tan_eff, mt_endpoint_eff=mt_end_eff)
print(f"FOUNDATION forms: end-point lambda(M_Pl)=0 -> M_t = {mt_end:.2f}; tangency min lambda=0 -> {mt_tan:.2f} GeV")
print(f"S4.1 lambda_eff (1 loop): tangency -> M_t = {mt_tan_eff:.2f} GeV (shift {mt_tan_eff - mt_tan:+.2f}); end-point -> {mt_end_eff:.2f}")

# S3.1: M_t needed for lambda(k_tr) = 0
print("S3.1 lambda(k_tr) = 0:")
s31 = []
for lk in (10.6, 11, 12, 13, 14, 15, 16, 17, 17.5, 18, 18.386, 18.5, 19.086):
    j = int(np.argmin(abs(L10 - lk))); m = root(MT, LAM[j]); s31.append((lk, m))
    print(f"   k_tr = 1e{lk:<6}: M_t = {m:7.2f} GeV")
out["S31"] = s31
k_meas = mu_cross; out["xi_needed_MPL"] = MPL / k_meas; out["xi_needed_MPLR"] = MPLR / k_meas
print(f"   measured M_t needs k_tr = {k_meas:.2e} GeV -> xi ~ M_Pl/k_tr = {MPL/k_meas:.1e} (reduced: {MPLR/k_meas:.1e})")

# S3.2: M_h at measured M_t from lambda(M_Pl) = 0 and from tangency
MH = np.arange(124.0, 132.0001, 0.02)
PH = profiles(start(172.57 * np.ones_like(MH), MH))
mh_end = root(MH, PH[-1, 4]); mh_tan = root(MH, PH[:, 4, :].min(axis=0))
out.update(mh_endpoint=mh_end, mh_tangency=mh_tan)
print(f"S3.2 M_h needed at M_t = 172.57: end-point {mh_end:.2f}, tangency {mh_tan:.2f} GeV (measured 125.20 +- 0.11)")

# ---- S2.1: a step of height h at scale m, tangency
print("S2.1 step model (additive, no feedback on running):")
s21 = []
for lm in (3, 5, 8, 10, 10.5, 10.6, 11, 13, 15):
    j = int(np.searchsorted(L10, lm)); pre = lam0[:j].min() if j > 0 else 1.0
    need = -lam0[j:].min()
    ok = pre >= -B
    s21.append((lm, float(need), bool(ok)))
    print(f"   step at 1e{lm:<5}: needs h = {need:.4f}; lambda before the step >= -B: {ok}")
out["S21"] = s21
print(f"   largest admissible step scale = instability scale {mu_cross:.2e} GeV (plus the B tolerance)")

# S2.1.2: noise
rng = np.random.default_rng(14)
N, NT = 2000, 30
ends = 0; tans = 0
for _ in range(N):
    ms = rng.uniform(3, 19, NT); hs = rng.uniform(-0.004, 0.004, NT)
    D = (hs[None, :] * (L10[:, None] >= ms[None, :])).sum(1)
    lt = lam0 + D
    ends += abs(lt[-1]) <= B; tans += abs(lt.min()) <= B
out.update(noise_endpoint=ends / N, noise_tangency=tans / N)
print(f"S2.1.2 noise ({N} histories x {NT} thresholds): pass end-point {ends/N:.3f}, pass tangency {tans/N:.3f}, gain x{(ends/N)/max(tans/N,1e-9):.1f}")

# S2.2: singlet mixing
h_need = -lam0.min()
for mS in (500, 1000, 3000):
    s2 = 2 * h_need * V ** 2 / (mS ** 2 - 125.2 ** 2)
    out[f"sin_theta_{mS}"] = math.sqrt(s2)
    print(f"S2.2 singlet m_S = {mS} GeV: sin^2 theta = {s2:.2e}, |sin theta| = {math.sqrt(s2):.3f}")

# S2.3.1: KSVZ quark (Dirac, colour triplet, Y = -1/3) above m_Q, one loop
db3, db1 = 2 / 3, 4 / 15
for mQ in (1e9, 1e10, 1e11):
    def extra(x, mu, mQ=mQ):
        e = np.zeros_like(x)
        if mu > mQ:
            e[0] = K * db1 * x[0] ** 2; e[2] = K * db3 * x[2] ** 2
        return e
    PQ = profiles(start(MT, 125.20 * np.ones_like(MT)), extra)
    m_tan_Q = root(MT, PQ[:, 4, :].min(axis=0)); m_end_Q = root(MT, PQ[-1, 4, :])
    j = int(np.argmin(abs(MT - 172.57)))
    g3pl = math.sqrt(PQ[-1, 2, j]); g3pl0 = math.sqrt(PG[-1, 2, j])
    lmin_Q = PQ[:, 4, j].min()
    out[f"KSVZ_{mQ:.0e}"] = dict(mt_tangency=m_tan_Q, mt_endpoint=m_end_Q, g3_MPL=g3pl, g3_MPL_SM=g3pl0, lam_min=float(lmin_Q))
    print(f"S2.3.1 KSVZ at {mQ:.0e}: tangency M_t {m_tan_Q:.2f} (SM {mt_tan:.2f}), end-point {m_end_Q:.2f}; g3(M_Pl) {g3pl:.4f} vs SM {g3pl0:.4f}; min lambda at measured M_t {lmin_Q:+.5f}")

# S3.4 scalaron
for Ne in (50, 55, 60):
    print(f"S3.4 scalaron r = 12/N^2, N = {Ne}: {12/Ne**2:.4f}")

study.record(STUDY_DIR, META, [GATE], json.loads(json.dumps(out, default=float)), "cpu", bool(GATE.passed))
