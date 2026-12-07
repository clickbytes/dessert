# 0003: the seesaw gate of P2 is a vacuum-lifetime bound

Date: 2026-12-07. Proposed by the assistant while reading the sources for P2; the owner approved the plan that carries it ("dobrze iteruj ten plan"). The owner may reverse it by a new file.

## Choice

Gate (c) of P2 no longer asks for "the M_N at which stability is lost". It asks for the M_N at which the vacuum lifetime equals the age of the universe, for m_nu 0.05 eV and three degenerate right-handed neutrinos.

## Why

Elias-Miro et al. 2011 (1112.3022, fig. 6 and the text under eq. 7) print "the upper bound on M_N obtained imposing that the lifetime of the SM vacuum exceeds the age of the universe": M_N < 10^14 GeV for m_nu about 0.05 eV. That is a metastability bound. The place where lambda first turns negative is a different, lower scale for the Standard Model alone and says nothing about M_N. A gate must reproduce what the source prints.

## How the engine will compute it

Buttazzo et al. 2013 (1307.3536, section 6.3) give the criterion, at L3:

- bounce action S = 8 pi^2 / (3 |lambda(Lambda_B)|), eq. 81, with Lambda_B at the smallest lambda (beta_lambda = 0), lambda(M_Pl) if that is beyond M_Pl;
- probability that the vacuum has decayed in the past light cone, P0 = 0.15 Lambda_B^4 / H0^4 exp(-S), eq. 83;
- the bound M_N* is where P0 = 1.

Inputs of the Standard Model part: central values of Buttazzo et al. (`matching.py`). Light neutrino mass m_nu = y_nu v^2 / M_N with v as in 1112.3022 (to be read off that paper and written in PLAN.md; v = 174 GeV is the value for which y_nu at the printed bound is about 0.4, matching the paper's "y_nu < 0.5", an arithmetic check to be repeated in PLAN.md).

## What it does not do

The engine uses the tree-level action, not the one-loop action of Isidori et al. that 1112.3022 uses, and runs the neutrino part at one loop. The tolerance (in PLAN.md, fixed before any run) is therefore a factor of 3 on M_N*, the printed "10^14" being one figure. A pass shows the lifetime criterion and the y_nu term are transcribed correctly to that accuracy; it does not show the bound to better.

## Fallback

If the criterion cannot be coded from eqs. 80 to 83 alone, gate (c) is dropped from P2 and moves to P5 with a new decision file. It is not replaced by a weaker test under the same name.
