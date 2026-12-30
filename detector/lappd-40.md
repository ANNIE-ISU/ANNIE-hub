---
title: "LAPPD #40"
domain: detector
tags: [lappd, mcp, photon-detection, lappd-40, c5-glass, aging]
links_to:
  - detector/lappd.md
  - detector/photon-detection-system.md
last_updated: "2026-12-30"
sources:
  - "Feng, Yue. Integration and Performance of Large Area Picosecond Photodetectors in the Accelerator Neutrino Neutron Interaction Experiment. Iowa State University PhD Dissertation, January 2026."
  - "He, Julie. LAPPD Integration in ANNIE. UC Davis PhD Dissertation, 2024."
---

# LAPPD #40

**Domain:** Detector  
**Links to:** [LAPPD Overview](lappd.md) · [Photon Detection System](photon-detection-system.md)  
**Last updated:** 2026-12-30

---

## Identity

| Field | Value |
|-------|-------|
| Incom serial number | #40 |
| MCP substrate | High-alkali **C5 glass** |
| ANNIE PAL designation | PAL with LAPPD 40 |
| Primary dataset | Dataset 1 (May 2022 – July 2023) |
| Status | **Retired** (gain dropped to zero by June 2023) |

---

## History and Deployment

LAPPD #40 was the **first LAPPD deployed in ANNIE** and the primary detector for the initial phase of LAPPD physics running. It was first taken standalone beam data starting **March 29, 2022** in the Booster Neutrino Beamline at Fermilab (5,796 events on standalone DAQ; not in the main ANNIE run-number sequence).

Deployment in the full ANNIE detector spanned **May 2022 through July 2023**, covering run numbers **3528–4450** and collecting ~655,000 triggered events across four sub-datasets:

| Period | Runs | Events | PoT (×10²⁰) | Notes |
|--------|------|--------|-------------|-------|
| 2022.5–2023.2 | 3528–4173 | 113,578 | 1.763 | Primary LAPPD 40 dataset |
| 2023.3–2023.5 | 4208–4314 | 227,565 | 0.510 | LAPPD 40 + SANDI I |
| 2023.2–2023.7 | 4180–4208, 4316–4450 | 269,664 | 0.648 | LAPPD 40 (ACDC swapped) + LAPPDs 64 and 63 also present |

The **three-LAPPD running period** (run 4180 onward) marked the first time ANNIE operated multiple LAPPDs simultaneously. During this period LAPPD #40 occupied the **center surfboard position** (slot 2 on the 10-ft PVC surfboard panel), which provides the best Cherenkov light coverage and lowest inner-structure shadowing of the three deployment positions.

### ACDC Swap

In early 2023, the two ACDCs reading out LAPPD #40 were swapped to investigate whether hardware changes could recover performance. This sub-period is recorded as a separate dataset entry. Despite the swap, the performance decline continued.

---

## Laser Test Characterization

LAPPD #40 was characterized extensively with a **PILAS PiL040X laser** (NKT Photonics, 405 nm ± 15 nm, <45 ps resolution) before and during its ANNIE deployment. All tests were conducted at ISU/UC Davis.

### Key Lab Tests

| Test | Date | HV | LVHV | Notes |
|------|------|----|------|-------|
| Single PE template extraction | 2021.01.07 | 2350 V | — | Pre-deployment; established deconvolution kernel |
| Pulse shape fit | 2022.02.07 | 2350 V | 12 V | ACC 2 fw 3.01; ACDCs 23 (right/bottom) and 30 (left/top); trigger mode 5; ND filters 1.0 and 2.0 |
| Parallel scan (propagation speed & attenuation) | 2022 January | 2250 V | 13.5 V | Laser tune 80% |
| Transverse scan (charge sharing) | 2022.01.23 | 2200 V | 13.5 V | Laser tune 80% |
| Crosstalk scan | 2022.02.07 | 2350 V | 12 V | Same dataset as pulse shape fit |

### Laser Results (Feng 2026, Ch. 6)

- **Sub-mm position resolution:** NNLS-based deconvolution on laser data achieved sub-mm transverse position resolution — one order of magnitude better than the 5.2 mm strip pitch.
- **Pulse template:** The single-PE template obtained from 2021.01.07 data was used as the deconvolution kernel for beam data analysis.
- **Crosstalk characterization:** Capacitive crosstalk between adjacent strips was quantified and shown to be a significant feature requiring modeling in reconstruction.
- **Propagation speed and signal attenuation:** Measured along the microstrip anode from the parallel scan; used to calibrate time-to-position conversion.

---

## In-Situ Performance: Gain Aging

LAPPD #40 uses **high-alkali C5 glass** as the MCP substrate material. This is now understood to be the root cause of its performance degradation.

### Performance Timeline

The event rate per proton-on-target (PoT) — a gain-independent measure of LAPPD sensitivity — showed a dramatic, irreversible decline during LAPPD #40's deployment:

- **May 2022 (first light):** Normal operation; stable event rate; Cherenkov light from beam neutrino interactions cleanly detected.
- **Late 2022:** Event rate per PoT beginning to decline.
- **Early–mid 2023:** Accelerating decline; ACDC swap performed but did not recover performance.
- **June 2023:** Event rate per PoT effectively reached **zero**. The LAPPD could no longer detect Cherenkov photons from neutrino interactions at a usable rate.

### Physical Mechanism

The alkali content of C5 glass causes outgassing within the LAPPD vacuum envelope. Alkali ions migrating to the MCP pore surfaces degrade the ALD emissive coating and reduce photocathode quantum efficiency. The result is an irreversible, dose-dependent gain decrease scaling with cumulative charge extracted from the MCPs.

LAPPD #40's experience provided the **first in-situ measurement of this aging effect** in a deployed neutrino detector.

---

## Significance

1. **First LAPPD to take beam data in ANNIE** and one of the first LAPPDs operated in a neutrino beamline.
2. **First in-situ demonstration of MCP aging** due to high-alkali substrate glass in a deployed experiment.
3. **Established the ANNIE LAPPD data-taking framework**: event building, timing corrections, PPS matching, and all associated ToolAnalysis software were developed and validated on LAPPD #40 data.
4. **First detection of Cherenkov light from beam neutrino interactions using an LAPPD** — the central physics result published in Adams et al. 2025.

---


---

## Operational History (from Slack)

*Source: ANNIE #lappd-sc, #shift, #sciboone_hall channels, 2022–2024.*

### First deployment and first neutrinos
LAPPD #40 was first operated standalone at SciBooNE Hall starting **March 29–30, 2022**. On **April 15, 2022**, Matt Wetstein announced in #general: *"first neutrinos ever seen on an LAPPD"* — the first time any LAPPD detected a neutrino interaction signal in an operating experiment.

### ACDC assignments
Confirmed from February 2023 Slack discussions:
- **ACDC 23** = top board
- **ACDC 30** = bottom board

### Aging diagnosis via rate comparison
Yue Feng compared event rates in July 2023:
- Run 3828 (June 2022): **1,055 events / 5 hours**
- Run 4441 (later): **752 events / 5.75 hours** — already declining

By July 21, 2023, the contrast with other LAPPDs was extreme: LAPPD #40 ~2 events per period vs. LAPPD #64 ~9,500 events. Amanda Weinstein noted it was likely to be pulled from the tank within days.

### Removal and inspection
- **September 21, 2023**: Backplate removed; photos show rust and salt deposits on external housing.
- Dark box tests October 2023: visible at 2400–2430 V only; nothing at nominal 2350 V.
- **MCP resistances (October 2023):** MCP1 = 9.36 MΩ, MCP2 = 10.3 MΩ
- **December 7, 2023**: Handed to Albert for disassembly and shipment to Incom.
- **Final MCP measurement (December 12, 2023):** MCP1 ≈ 2 MΩ (Incom reference: 12.4 MΩ), non-linear — clearly dead.
- **January 4, 2024**: Shipped back to Incom.

### Trigger card inspection
March 26, 2024: Inspection of LAPPD #40's trigger card revealed multiple missing components. This was initially alarming, but the board was an earlier layout version — not all missing locations were populated on that design. U15 chip was confirmed missing regardless.

---

## Notes for Future Work

- Incom testing documents for LAPPD #40 (pre-delivery) have not yet been ingested; will add QE maps, gain uniformity, and MCP resistance.
- LAPPD #40 is retired. Its PAL assembly may be repurposed or retained as a reference unit.
