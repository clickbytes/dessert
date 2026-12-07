"""Study P8: the scorecard of the two camps by the sealed rule (sealed/P8-scoring-rule.md; PLAN.md, frozen)."""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
from scipy.stats import norm

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from dessert import qcd, study  # noqa: E402

D, META = study.open_run(__file__)
NROWS = 15
lines = []


def say(s=""):
    print(s)
    lines.append(s)


def gauss_bits(mu, sp, x, sm, R):
    return math.log2(R * norm.pdf(x, mu, math.hypot(sp, sm)))


def window_bits(W, x, sm, R, period=None):
    width = sum(b - a for a, b in W)
    p = 0.0
    for a, b in W:
        shifts = (-period, 0, period) if period else (0,)
        for s in shifts:
            p += norm.cdf(b + s, x, sm) - norm.cdf(a + s, x, sm)
    return math.log2(R * p / width)


g = [study.Gate(x["name"], x["target"], x["tolerance"]) for x in META["gate"]]
g[0].check(gauss_bits(170.97, 0.48, 170.97, 0.1, 150.0))
g[1].check(gauss_bits(0.9635, 0.0019, 0.9649, 0.0042, 0.2))

# E14: the range and the measurement converted with dm/dM at the critical mass
dmdM = float((qcd.to_msbar(171.47, 0.1180, 4) - qcd.to_msbar(170.47, 0.1180, 4)) / 1.0)
e14_best = gauss_bits(161.44, 0.29, 161.44, math.hypot(0.1 * dmdM, 0.023), 150.0 * dmdM)
e1_best = gauss_bits(170.97, 0.48, 170.97, 0.1, 150.0)
e1_today = gauss_bits(170.97, 0.48, 172.60, math.hypot(0.27, 0.5), 150.0)
e15_best = gauss_bits(0.0589, 0.0003, 0.0589, 0.01, 0.3)
ns_HI_today = gauss_bits(0.9635, 0.0019, 0.9743, 0.0034, 0.2)
ns_HI_best = gauss_bits(0.9635, 0.0019, 0.9635, 0.002, 0.2)
e12_ns_today = window_bits([(0.962, 0.966)], 0.9743, 0.0034, 0.2)
e12_ns_best = window_bits([(0.962, 0.966)], 0.964, 0.002, 0.2)
e12_axion_best = math.log2(3.0 / math.log10(200 / 50))
W8 = [(5.0, 40.0), (320.0, 355.0)]
e8_delta_today = window_bits(W8, 218.0, 32.0, 360.0, period=360.0)
e8_delta_best = window_bits(W8, 22.5, 15.0, 360.0, period=360.0)
e8_sum_best = window_bits([(0.060, 0.084)], 0.072, 0.01, 0.3)
charge = math.log2(NROWS)

parts = {
    "E1 top, today": e1_today, "E1 top, best": e1_best, "E14 top, best": e14_best, "E15 sum, best": e15_best,
    "E10 n_s, today": ns_HI_today, "E10 n_s, best": ns_HI_best, "E12 n_s, today": e12_ns_today,
    "E12 n_s, best": e12_ns_best, "E12 axion, best": e12_axion_best, "E8 delta, today": e8_delta_today,
    "E8 delta, best": e8_delta_best, "E8 sum, best": e8_sum_best, "dm/dM": dmdM, "charge": charge,
}
for k, v in parts.items():
    say(f"   {k}: {v:+.2f}")
totals = {
    "H_D with E13, today": e1_today - charge,
    "H_D with E10, today": e1_today + ns_HI_today - charge,
    "H_D with E13, best": e14_best + e15_best - charge,
    "H_D with E10, best": e14_best + e15_best + ns_HI_best - charge,
    "H_O, today": e12_ns_today + e8_delta_today - charge,
    "H_O, best": e12_ns_best + e12_axion_best + e8_delta_best + e8_sum_best - charge,
}
say()
for k, v in totals.items():
    say(f"   {k}: {v:+.2f} bits")
bestD = max(totals["H_D with E13, best"], totals["H_D with E10, best"])
bestO = totals["H_O, best"]
pref = "no preference" if abs(bestD - bestO) < 1 else ("H_D" if bestD > bestO else "H_O")
bar = "neither camp above 10 bits" if max(bestD, bestO) <= 10 else "a camp above 10 bits in the best case"
say(f"reading: best cases H_D {bestD:+.2f}, H_O {bestO:+.2f}: {pref}; {bar}")
say()
for x in g:
    say(x.line())
passed = all(x.passed for x in g)
say(f"all gates passed: {passed}; may be read: {passed}")
(D / "output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
study.record(D, META, g, {"parts": parts, "totals": totals, "preference": pref, "bar": bar}, "cpu (arithmetic)", passed)
