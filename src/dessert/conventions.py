"""One convention for the Higgs portal, and the conversions from each paper's own.

House convention (CHARTER.md section 2): V = lambda |H|^4 with m_h^2 = 2 lambda v^2 (v = 246 GeV), and for a real
singlet S:  (1/2) lam_hS S^2 |H|^2 + (1/4) lam_S S^4.   In it:
    one-loop term of the singlet in 16 pi^2 d lambda / d ln mu :  + (1/2) lam_hS^2
    tree-level threshold of a singlet with a vacuum value       :  d lambda = lam_hS^2 / (4 lam_S)
Every function returns house-convention couplings. Sources: literature/ notes of the same arXiv numbers.

Status of each conversion. The portal normalisations are fixed by the papers' own one-loop terms and thresholds, which
were read (tests/test_framework.py checks them against each other). The self-coupling of from_khan_rakshit was
confirmed at L3 in study P2 (1407.6015 eq. 2, (lam_S/4!) S^4, and eq. 7, whose 3 lam_S^2 + 12 kappa^2 becomes
18 lam_s^2 + 2 lam_hS^2 in ours; tests/test_extended.py). That of from_gambit is still from memory; P2 uses GAMBIT only
with lam_S = 0, where it does not matter.
Papers whose normalisation has not been confirmed (Gonderinger et al. 0910.3167, Farina et al. 1303.7244) have no
function here on purpose.
"""
from __future__ import annotations


def from_lebedev(lam_hs, lam_s):
    """arXiv 1203.0156: V = (1/4) lam_hs s^2 h^2 + (1/4) lam_s s^4, with |H|^2 = h^2/2. Same as the house convention."""
    return lam_hs, lam_s


def from_gambit(lam_hS, lam_S):
    """arXiv 1705.07931 and 1306.4710: (1/2) lam_hS S^2 |H|^2 + (1/4) lam_S S^4. Same as the house convention."""
    return lam_hS, lam_S


def from_khan_rakshit(kappa, lam_S):
    """arXiv 1407.6015: (kappa/2) |Phi|^2 S^2 + (lam_S/4!) S^4. The portal is the house one; the quartic is 6 times ours."""
    return kappa, lam_S / 6


def from_elias_miro_complex(lam_HS, lam_S):
    """arXiv 1203.0237, complex singlet: 2 lam_HS |H|^2 |S|^2 + lam_S |S|^4. With |S|^2 = s^2/2 for the radial mode."""
    return 2 * lam_HS, lam_S


def beta_lambda_singlet(lam_hS):
    """The real singlet's one-loop term in 16 pi^2 d lambda / d ln mu."""
    return 0.5 * lam_hS ** 2


def threshold(lam_hS, lam_S):
    """Tree-level jump of lambda at the mass of a singlet with a vacuum value: lambda_above - lambda_below."""
    return lam_hS ** 2 / (4 * lam_S)
