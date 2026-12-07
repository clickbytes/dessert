+++
id = "pdg-2026-top-alphas"
title = "Review of Particle Physics 2026: t-quark mass listing and the QCD review (alpha_s)"
authors = "Particle Data Group (F. Takahashi et al.)"
year = 2026
level = "L3"
read_on = "2026-12-07"
reader = "agent, text extracted from the PDG PDFs of the 2026 edition (pypdf)"
url = "https://pdg.lbl.gov/2026/listings/rpp2026-list-t-quark.pdf"
used_in = ["P7"]
title_checked = true
+++

# Particle Data Group 2026: the t-quark mass listing and the QCD review

Int. J. Mod. Phys. A 41, 2630011 (2026). How much was read: the first pages of the t-quark listing (direct measurements) and the sections of the QCD review ("Quantum Chromodynamics", revised August 2025, J. Huston) that fix alpha_s. The review "61. Top Quark" (revised September 2025 by Canelli, Knue and Maltoni; 82 pages) was read on 2026-12-07 from the PDF (text extracted locally), Sections 61.1 and 61.2.5.1 in full and the rest searched. With it the parts this note uses are read in full: L3.

## Content used (verbatim, from the extracted text)

- Listing, direct measurements: "They are sensitive to the top quark mass used in the MC generator that is usually interpreted as the pole mass, but the theoretical uncertainty in this interpretation is hard to quantify."
- "OUR AVERAGE of 172.60 ± 0.27 GeV is an average of top mass measurements from LHC and Tevatron Runs." ("Error includes scale factor of 1.5.") The Tevatron average listed is 174.30 ± 0.35 ± 0.54 GeV; the ATLAS+CMS combination 172.52 ± 0.14 ± 0.30 GeV.
- Listing, cross-section section: "The top quark MS or pole mass can be extracted from a measurement of σ(tt) by using theory calculations. We quote below the MS mass." Its OUR AVERAGE is 162.5 +2.1 −1.5 GeV (ATLAS 2019 ℓ+ET+≥5j 162.9 ± 0.5 ± 1.0 +2.1 −1.2; D0 2011 160.0 +4.8 −4.3). The average of the direct measurements has χ² 18.5 and confidence level 0.018.
- QCD review, eq. 9.25: "αs(m_Z²) = 0.1180 ± 0.0009 (PDG 2025 average)"; without lattice, eq. 9.24: 0.1178 ± 0.0010; FLAG 2024 estimate, eq. 9.23: 0.1183 ± 0.0007.

## The Top Quark review (read 2026-12-07)

- Eq. 61.1, the pole–MS-bar relation to four loops: "m_t^pole = m_t^MS(m_t)[1 + 0.4244 αs + 0.8345 αs² + 2.375 αs³ + (8.49 ± 0.25) αs⁴]", which for "αs = αs^(6)(m_t) = 0.1088 and m_t^pole = 172.5 GeV gives m_t^MS(m_t) = 162.69 ± 0.006 GeV". These are the coefficients of `qcd.series`.
- The difference between the pole mass and the mass from direct measurements "is expected to be of order Q0 · αs(Q0) with Q0 ∼ 1 GeV, i.e., of order 0.5 GeV."
- 61.2.5.1: "The combined result is m_t = 172.52 ± 0.33 GeV" (ATLAS+CMS, 7 and 8 TeV). Direct measurements "correspond to the parameter used in Monte Carlo generators, which is closely related to the pole mass"; "the renormalon ambiguity to be below 250 MeV"; ambiguities from the parton-shower cut-off "can be of the order of 500 MeV".
- 61.1: "Above m_t = 171 GeV ... λ becomes negative at the Planck scale"; "there is some tension at the 1.7 σ level" between the indirect pole mass from electroweak data, 175.2 ± 1.8 GeV, and the direct 172.52 ± 0.33 GeV.
- No projected precision for an e+e− threshold scan is printed; the review mentions only that "a peak is predicted in e+e− scattering at the tt threshold".
- What this means for P7: the 0.5 GeV that row A′ adds to the 0.27 GeV is the review's own order of magnitude for the MC–pole difference.

## Why it matters

P7 asks whether D_obs differs from zero. Its inputs are a top mass whose definition is the open question (a Monte Carlo mass, "usually interpreted as the pole mass", is not the pole mass or the MS-bar mass that the matching of `matching.start` expects) and alpha_s. The 172.60 GeV here is a Monte Carlo mass, 0.74 GeV below the 173.34 of 1307.3536 used by SEED; P7 must say which definition goes into the instrument and by how much it moves lambda(M_Pl) (the instrument, once validated, does that).

## Not checked

- Numbers are an agent's reading of text extracted from the PDF; none was compared visually with the page.
- The 162.5 GeV is an MS-bar mass at its own scale (the listing does not say here that it is m_t(m_t)); how it relates to the pole mass the matching expects is a computation for P7, not a number to be recalled.
