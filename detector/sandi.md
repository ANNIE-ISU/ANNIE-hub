---
title: "SANDI (Scintillator for ANNIE Neutrino Detection Improvement)"
domain: detector
tags: [sandi, wbls, scintillator, water-based-liquid-scintillator, neutron-detection]
links_to:
  - detector/water-cherenkov-detector.md
  - detector/photon-detection-system.md
  - detector/overview.md
last_updated: "2026-12-30"
sources:
  - "Feng, Yue. Integration and Performance of Large Area Picosecond Photodetectors in the Accelerator Neutrino Neutron Interaction Experiment. Iowa State University PhD Dissertation, January 2026."
  - "ANNIE Collaboration. Deployment of water-based liquid scintillator in the accelerator neutrino neutron interaction experiment, 2024."
---

# SANDI (Scintillator for ANNIE Neutrino Detection Improvement)

**Domain:** Detector  
**Links to:** [Water Cherenkov Detector](water-cherenkov-detector.md) · [Photon Detection System](photon-detection-system.md)  
**Last updated:** 2026-12-30

---

## What This Is

**SANDI** (Scintillator for ANNIE Neutrino Detection Improvement) is a Water-Based Liquid Scintillator (WbLS) vessel deployed inside the ANNIE water Cherenkov tank. It is coaxial with the beam axis and positioned at the tank center, providing enhanced neutron detection capability through scintillation light from neutron captures.

WbLS is a mixture of water and organic liquid scintillator at low concentrations (typically a few percent by weight). It enables ANNIE to detect both Cherenkov and scintillation light from the same interaction, improving the experiment's ability to tag neutrons from neutrino interactions — ANNIE's primary physics goal.

The 2024 ANNIE Collaboration paper (Adams et al.) documents the deployment.

---

## Deployment History

SANDI was deployed in two distinct periods within the ANNIE physics run:

### SANDI I

| Field | Detail |
|-------|--------|
| Deployment period | 2023.3 – 2023.5 |
| Run numbers | 4208–4314 |
| Events | 227,565 |
| PoT | 0.510 × 10²⁰ |
| Concurrent LAPPDs | LAPPD #40 (primary) |

SANDI I overlapped with the later phase of LAPPD #40's deployment, before LAPPD #40's gain dropped to zero in June 2023.

### SANDI II

| Field | Detail |
|-------|--------|
| Deployment period | 2024.10 – 2025.2 |
| Run numbers | 5081–5328 |
| Events | 517,529 |
| PoT | 0.775 × 10²⁰ |
| Concurrent LAPPDs | LAPPDs #64, #58, #39 (multi-LAPPD running) |

SANDI II coincided with the multi-LAPPD running period and the LAPPD #64/#39 temporary removal window (early 2025), giving LAPPD #58 as the sole active LAPPD for a sub-period within this run range.

---

## Physics Goal

The SANDI vessel provides enhanced neutron detection compared to the Gd-loaded water alone. When a neutron is captured in the WbLS (by a Gd nucleus from dissolved gadolinium sulfate or by hydrogen in the WbLS), the resulting gamma rays can produce scintillation light detectable by the PMT array. The combination of Gd-water (for neutron capture via gadolinium) and WbLS (for scintillation) aims to improve ANNIE's neutron tagging efficiency, which is critical for measuring final-state neutron multiplicity in neutrino interactions.

SANDI periods are **excluded from the main LAPPD beam data analysis** in Feng 2026 (Table 5.2 notes SANDI I and II separately). The SANDI-free dataset of 2,484,607 functional LAPPD events is used for the primary LAPPD performance and reconstruction studies.

---

## Notes for Future Work

- Detailed SANDI performance results (neutron detection efficiency, background rates, WbLS optical properties) are documented in the 2024 ANNIE Collaboration paper.
- The relationship between SANDI deployment and LAPPD shadowing studies has not been fully analyzed.
- Future SANDI deployments may be extended or modified based on Phase II results.
