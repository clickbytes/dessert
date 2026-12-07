+++
id = "pdg-2026-top-alphas"
title = "Review of Particle Physics 2026: t-quark mass listing and the QCD review (alpha_s)"
authors = "Particle Data Group (F. Takahashi et al.)"
year = 2026
level = "L2"
read_on = "2026-12-07"
reader = "agent, text extracted from the PDG PDFs of the 2026 edition (pypdf)"
url = "https://pdg.lbl.gov/2026/listings/rpp2026-list-t-quark.pdf"
used_in = ["P7"]
title_checked = true
+++

# Particle Data Group 2026: the t-quark mass listing and the QCD review

Int. J. Mod. Phys. A 41, 2630011 (2026). How much was read: the first pages of the t-quark listing (direct measurements) and the sections of the QCD review ("Quantum Chromodynamics", revised August 2025, J. Huston) that fix alpha_s. The review "The Top Quark" were **not** read, so this note is L2 and no gate may rest on it.

## Content used (verbatim, from the extracted text)

- Listing, direct measurements: "They are sensitive to the top quark mass used in the MC generator that is usually interpreted as the pole mass, but the theoretical uncertainty in this interpretation is hard to quantify."
- "OUR AVERAGE of 172.60 ± 0.27 GeV is an average of top mass measurements from LHC and Tevatron Runs." ("Error includes scale factor of 1.5.") The Tevatron average listed is 174.30 ± 0.35 ± 0.54 GeV; the ATLAS+CMS combination 172.52 ± 0.14 ± 0.30 GeV.
- Listing, cross-section section: "The top quark MS or pole mass can be extracted from a measurement of σ(tt) by using theory calculations. We quote below the MS mass." Its OUR AVERAGE is 162.5 +2.1 −1.5 GeV (ATLAS 2019 ℓ+ET+≥5j 162.9 ± 0.5 ± 1.0 +2.1 −1.2; D0 2011 160.0 +4.8 −4.3). The average of the direct measurements has χ² 18.5 and confidence level 0.018.
- QCD review, eq. 9.25: "αs(m_Z²) = 0.1180 ± 0.0009 (PDG 2025 average)"; without lattice, eq. 9.24: 0.1178 ± 0.0010; FLAG 2024 estimate, eq. 9.23: 0.1183 ± 0.0007.

## Why it matters

P7 asks whether D_obs differs from zero. Its inputs are a top mass whose definition is the open question (a Monte Carlo mass, "usually interpreted as the pole mass", is not the pole mass or the MS-bar mass that the matching of `matching.start` expects) and alpha_s. The 172.60 GeV here is a Monte Carlo mass, 0.74 GeV below the 173.34 of 1307.3536 used by SEED; P7 must say which definition goes into the instrument and by how much it moves lambda(M_Pl) (the instrument, once validated, does that).

## Not checked

- Numbers are an agent's reading of text extracted from the PDF; none was compared visually with the page.
- The 162.5 GeV is an MS-bar mass at its own scale (the listing does not say here that it is m_t(m_t)); how it relates to the pole mass the matching expects is a computation for P7, not a number to be recalled.
