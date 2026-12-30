---
title: "LAPPD #39"
domain: detector
tags: [lappd, mcp, photon-detection, lappd-39]
links_to:
  - detector/lappd.md
  - detector/photon-detection-system.md
last_updated: "2026-12-30"
sources:
  - "Feng, Yue. Integration and Performance of Large Area Picosecond Photodetectors in the Accelerator Neutrino Neutron Interaction Experiment. Iowa State University PhD Dissertation, January 2026."
---

# LAPPD #39

**Domain:** Detector  
**Links to:** [LAPPD Overview](lappd.md) · [Photon Detection System](photon-detection-system.md)  
**Last updated:** 2026-12-30

---

## Identity

| Field | Value |
|-------|-------|
| Incom serial number | #39 |
| MCP substrate | High-alkali **C5 glass** (inferred from aging; Amanda Weinstein confirmed Oct 2025) |
| Deployment period | April 2024 – January 2026 (multiple maintenance removals) |
| Deployment position | **Lower left** (slot 1) in multi-LAPPD running |
| Status | **Retired** — MCP2 shorted (80 Ω), January 2026 |

---

## History and Deployment

LAPPD #39 was first deployed in ANNIE in **April 2024** (first successful deployment April 16; two earlier attempts on April 4 and April 9 failed due to 3.3V power issues in the LVHV) as part of the transition to three-LAPPD running, alongside LAPPDs #64 and #58. It operated through **July 2025**:

| Period | Runs | Events | PoT (×10²⁰) | Config |
|--------|------|--------|-------------|--------|
| 2024.3–2024.5 | 4763–4810 | 248,296 | 0.493 | LAPPDs 64, 58, **39** |
| 2024.5–2024.7 | 4810–4965 | 659,998 | 0.801 | LAPPDs 64, 58, **39** (MRD malfunctioning) |
| 2024.10–2025.2 | 5081–5328 | 517,529 | 0.775 | LAPPDs 64, 58, **39**, SANDI II |
| 2024.12–2025.7 | 5329–5668 | 1,853,069 | 2.374 | LAPPDs 64, 58, **39**, 151 |

LAPPD #39 and LAPPD #64 were **temporarily removed** in early 2025. During this period, only LAPPD #58 was operational within the runs 5081–5328 period.

In three-LAPPD running, the three surfboard slots correspond to: center (slot 2), lower left (slot 1), and upper right (slot 3). LAPPD #39 occupied the **lower left position**.

---

## In-Situ Performance

No significant aging was observed for LAPPD #39 during its deployment, consistent with the other 2024-era LAPPDs (#58, #64) which appear to use low-alkali substrate glass. Detailed per-LAPPD performance characterization in Feng 2026 focuses primarily on LAPPDs #40 and #58; LAPPD #39's performance is included in overall multi-LAPPD statistics without individual analysis.

---

## Shadowing: Lower Left Position

The lower left deployment position is the most heavily shadowed of the three LAPPD positions in ANNIE. Inner structure perches at the lower left significantly block the LAPPD's view of Cherenkov light from many muon trajectories.

From the shadowing studies in Feng 2026, Ch. 7:
- The **lower left LAPPD** has the **largest shadowed fraction** of tank volume among the three positions.
- It performs best for **muons entering from the lower left** of the tank and pointing toward the tank center — the topology least blocked by inner structure.
- The low-shadowing event map for the lower left LAPPD is more restricted than for center or upper right, limiting its utility for some analyses.

---


---

## Operational History (from Slack)

*Source: ANNIE #lappd-sc, #shift, #sciboone_hall channels, 2024–2026.*

### First deployment attempts — April 2024
Three attempts were needed to deploy LAPPD #39:
- **April 4, 2024**: Failed — 3.3V power issue on LVHV.
- **April 9, 2024**: Failed — loose cable in 3V3 line or loose terminal block.
- **April 16, 2024**: Successfully deployed! DAQ: ID 0 = LAPPD #64, ID 1 = LAPPD #39.
- Confirmed working in tank April 18. Removed May 1 due to connector issues; redeployed May 8 after new CAT6A connectors installed.

### July 2024: Acrylic window damage
On removal July 3, 2024, inspection found the acrylic window was bent. Trigger board repaired by Albert. Redeployed July 31.

### August 2024: LAPPD #151 build decision
On July 16, Albert given go-ahead to assemble LAPPD #151 for testing, using LAPPD #39 as reference.

### October 2024: Power outage recovery
After a prolonged (~1.5 day) power outage, LAPPD #39 lost communication. Normal operation restored within days.

### Winter 2024–2025: Intermittent HV and mixed frames
November–December 2024: LAPPD #39 showed repeated HV disable problems and mixed data frames at high voltage. Cathal Sweeney identified the issue as a data rate problem (trigger threshold dependent), not purely HV-specific. LAPPD #39 was removed December 17 after repeated failures.

### January 2025: Systematic testing
Extended dark box testing at multiple HV values: 0V, 2250V, nominal. Yue Feng's data processing revealed the data-taking rate depends on trigger threshold.

### January 30, 2025: Redeployed; LAPPD #64 removed
LAPPD #39 redeployed January 30 while LAPPD #64 was removed. Salt bridge resistance dropped to 40 kΩ almost immediately (triggering shutdown alarm).

### February 2025: New housing
Data taken in new waterproof housing at nominal voltage 2550V. Data path: 

### March 2025: Pogo pin failure — 8 of 28 strips
Pre-deployment beep test showed **8 of 28 strip connections had no continuity** — pogo pin misalignment. LAPPD taken to Albert for repair.

### April 2025: Photocathode continuity test
Beep test from indium seal to photocathode: LAPPD #39 showed **no continuity**, confirming the pogo pin problem. After Albert's repair: solid connectivity confirmed.

### April 11, 2025: Redeployment after full repair
All tests passed; LAPPD #39 successfully deployed April 11. GoPro inspection confirmed limited space between housing and ANNIE frame (shadowing cannot be reduced).

### April 14–28, 2025: Trigger board I2C failure
Two days after deployment, trigger board communication failed (threshold readback = −7V). Root cause: I2C lines on PIC staying high/low when unpowered. Albert worked on LVHV. Redeployed April 28.

### July 2, 2025: Final trigger board repair before LAPPD #151 deployment
Trigger board power connector reseated (removed, retested stable 2 hrs, bucket tested, redeployed July 3).

### September 23, 2025: Removed for AmBe measurement
LAPPD #39 removed temporarily to move AmBe source. Trigger board comms problem "persisted until we gently tugged on the ground wire" — a persistent weak connection.

### October 20, 2025: Redeployed; LAPPD #151 removed same day
LAPPD #39 returned to lower-left slot while LAPPD #151 came out for maintenance.

### January 2026: MCP2 short — RETIRED
- **January 9, 2026**: Removed from tank (slow control issues).
- **January 13, 2026**: MCP resistances measured:
  - MCP1 = 15.32 MΩ (normal)
  - **MCP2 = 80 Ω — shorted**
- Amanda Weinstein: *"RIP LAPPD 39, we hardly knew ye."*
- Planned next steps: cannibalize electronics for reuse; RMA to Incom; acquire LAPPD #43 from Joe Pastika for Albert to prepare as replacement.

### Recurring failure pattern: I2C trigger board communication
LAPPD #39 suffered the same trigger board communication failure (readback = −7V) multiple times across 2024–2025. The root causes identified over time:
1. Loose power connector on trigger board
2. I2C PIC lines staying at wrong voltage levels (requires physical unplugging)
3. Ground wire connection (reseating fixed one instance)

This recurrence suggests a fundamental design weakness in the trigger board / LVHV interface for this unit.

---

## Notes for Future Work

- Incom testing documents for LAPPD #39 have not yet been ingested.
- The reason for LAPPD #39's temporary removal in early 2025 (along with LAPPD #64) is not documented in Feng 2026.
- Detailed individual performance studies have not yet been completed for LAPPD #39.
