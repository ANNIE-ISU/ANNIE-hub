---
title: "LAPPD #64"
domain: detector
tags: [lappd, mcp, photon-detection, lappd-64]
links_to:
  - detector/lappd.md
  - detector/photon-detection-system.md
last_updated: "2026-12-30"
sources:
  - "Feng, Yue. Integration and Performance of Large Area Picosecond Photodetectors in the Accelerator Neutrino Neutron Interaction Experiment. Iowa State University PhD Dissertation, January 2026."
  - "He, Julie. LAPPD Integration in ANNIE. UC Davis PhD Dissertation, 2024."
---

# LAPPD #64

**Domain:** Detector  
**Links to:** [LAPPD Overview](lappd.md) · [Photon Detection System](photon-detection-system.md)  
**Last updated:** 2026-12-30

---

## Identity

| Field | Value |
|-------|-------|
| Incom serial number | #64 |
| MCP substrate | Mixed: one **C14 glass** (low-alkali) + one **C5 glass** (high-alkali); MCP2 likely C5 (confirmed June 2025) |
| ANNIE PAL designation | PAL with LAPPD 64 |
| Initial deployment | June 2023 (with hardware problems) |
| Primary deployment | June 2023 – January 2025 (multiple maintenance cycles) |
| Deployment position | **Center** (slot 2) in multi-LAPPD running |
| Status | Retired from active deployment early 2025 (MCP2 degrading); in lab for characterization |

---

## History and Deployment

LAPPD #64 was first deployed in ANNIE in **June 2023**, alongside LAPPD #63, as part of the initial multi-LAPPD running. This initial deployment was affected by **hardware problems** that limited its usefulness in the June–July 2023 period.

LAPPD #64 became the **primary LAPPD** from March 2024 onward and is the highest-statistics contributor to the multi-LAPPD dataset:

| Period | Runs | Events | PoT (×10²⁰) | Role |
|--------|------|--------|-------------|------|
| 2023.6–2023.7 | 4316–4450 | (part of 269,664) | (part of 0.648) | First deployment; hardware issues; also with LAPPDs 40 and 63 |
| 2024.3–2024.5 | 4763–4810 | 248,296 | 0.493 | **Primary**; with LAPPDs 58, 39 |
| 2024.5–2024.7 | 4810–4965 | 659,998 | 0.801 | **Primary**; with LAPPDs 58, 39 (MRD malfunctioning) |
| 2024.10–2025.2 | 5081–5328 | 517,529 | 0.775 | **Primary**; with LAPPDs 58, 39, SANDI II |
| 2024.12–2025.7 | 5329–5668 | 1,853,069 | 2.374 | **Primary**; with LAPPDs 58, 39, 151 |

LAPPD #64 and #39 were **temporarily removed** in early 2025. During this removal period, only LAPPD #58 was operational within runs 5081–5328.

In three-LAPPD running (late 2024–2025), LAPPD #64 occupied the **center surfboard position** (slot 2), which provides optimal Cherenkov light coverage and lowest inner-structure shadowing.

The completed LAPPD #64 PAL assembly is shown in Fig. 3.4 of Feng 2026.

---

## Laser Test Characterization

### Gain vs. Voltage Test (Feng 2026, Appendix B §B.3)

| Field | Detail |
|-------|--------|
| Test date | 2022.09.01 |
| LVHV voltages tested | 3.4 V, 3.1 V, 1.8 V |
| High voltage | 2400 V |
| ACC firmware | 3.01 |
| ACDC firmware | a3.10 |
| ACDCs | Right: 24; Left: 28 |
| Trigger | External pulse generator SRS DG535, 50 Hz self-trigger |

This test established the gain–voltage relationship for LAPPD #64 and informed the operating voltage selection for ANNIE deployment.

---

## ACDC Missing Ticks

The **ACDC missing ticks** phenomenon — random, sub-ns clock tick losses in the ACDC ring buffer counter — was first identified and analyzed on LAPPD #64 data (Fig. 4.19 in Feng 2026 uses run 4765 from the 2024 physics run).

After the hardware fix to the ACC jumper CTRL1 was applied in July 2023 (correcting a ~5 µs/sec systematic clock drift), the remaining timing instability manifested as random missing ticks accumulating at <1 ns/sec. The correction algorithm — which accumulates and reapplies missed ticks — was developed and validated on LAPPD #64 data.

---

## In-Situ Performance

LAPPD #64 operated stably across both the 2024 and 2025 ANNIE beam years, accumulating the largest total event count among all deployed LAPPDs. No rapid aging of the type that affected LAPPD #40 (C5 glass) was observed. The hardware problems during June 2023 were resolved before the main 2024 physics run.

---

## Shadowing Studies

As the center LAPPD in three-LAPPD running (Feng 2026, Ch. 7):

- The **center LAPPD** has good coverage of central tank interactions (beam axis passes near tank center).
- Inner structure perch shadowing is present but the low-shadow region is well-defined and validates beam direction reconstruction.
- High-m (high multiplicity) events peak at the low-shadowing region; low-m events are more spread with an enhancement at the upper part (possibly related to surfboard position uncertainty of ~2 cm).

---

## Significance

1. **Primary LAPPD** for ANNIE's highest-statistics datasets (2024–2025 beam years).
2. **Demonstrated multi-year reliability** in a neutrino beam environment without aging.
3. **ACDC missing ticks study** was anchored on LAPPD #64 data, leading to a timing correction that improved all subsequent LAPPD timing analysis.
4. Participated in **first simultaneous three-LAPPD deployment** in ANNIE.

---


---

## Operational History (from Slack)

*Source: ANNIE #lappd-sc, #shift, #sciboone_hall channels, 2023–2025.*

### Pre-deployment: LVHV failure — March 2023
During final pre-deployment testing at SciBooNE Hall in March 2023, LAPPD #64 suffered an LVHV failure: voltage could be commanded but read back as 0V. Investigation identified chip **U405 had come free from its ground pad**. LAPPD #64 was removed March 23 while LAPPD #63 was reinstalled.

Bucket test at SciBooNE (March 28–31) confirmed the HV worked outside the tank. LAPPD #64 was redeployed **June 1, 2023**, beginning the first true three-LAPPD configuration.

### ACDC assignments (June 2023)
Confirmed from June 2023 Slack:
- **ACDC 24** = top board
- **ACDC 28** = bottom board
- DAQ: bb4v2, IP 192.168.163.88

New RPi set up at IP 192.168.163.89. Run 4441 (June 23, 2023): LAPPD #64 clearly sees beam peak while LAPPD #40 shows dramatically fewer events.

### Clock timing issues — July 2023
Amanda Weinstein (July 31, 2023): *"The second ACDC on LAPPD #64 is way off all the time — clearly broken."* (In timing sense — this is the "post-July 2023 random missing ACDC ticks" correction documented in Feng 2026.)

### March 2024: Missing ACDC ticks discussion
Discussion with Incom's David Greenshields about LAPPD #64 missing ACDC ticks: **22–30% frequency** vs. LAPPD #40 at 10%. This was the primary focus of the missing-ticks investigation documented in Feng 2026.

### Year-end inspection — December 2023
Removed November 30, 2023 for inspection:
- Housing: mostly fine; minor corner corrosion; one lost screw
- **MCP resistances (December 6, 2023):** MCP1 = 13.83 MΩ (Incom: 13.1), MCP2 = 2.98 MΩ (Incom: 4.1)
- ACDCs fixed: cable ends cut and reseated.

### February 9, 2024: Redeployment
After bucket testing with new salt bridge (dry resistance ~11 MΩ). Run 4736: *"perfect, no frequent reset problem and no drift"* after ACDC cable swap.

### May 2024: Trigger board failure
LAPPD #64 trigger board communication lost May 17; BoB swap; removed May 20. Redeployed May 28.

### June 2024 onwards: HV monitoring fluctuations
LAPPD #64 showed intermittent HV monitoring fluctuations. Power cycling June 25 helped temporarily. The root cause was not definitively identified.

### December 2024: Recovery via threshold adjustment
December 5, 2024: LAPPD #64 recovered by lowering DAC threshold (DAC limit = 7mV; below that, trigger board produces noise). Marvin confirmed: *"LAPPD 64 is back!!!"*. All three LAPPDs (#64, #58, #39) confirmed simultaneously taking beam data December 11.

### January 30, 2025: Removed from tank
LAPPD #64 removed January 30, 2025 for investigation of intermittent ACDC detection issues. LAPPD #39 redeployed same day.

### MCP2 degradation confirmed — April 2025
MCP resistances measured April 17, 2025 (at 0V with DMM):
- MCP1 = 15.26 MΩ
- MCP2 = 3.34 MΩ

Trajectory: Incom value 4.1 MΩ → December 2023: 2.98 MΩ → April 2025: 3.34 MΩ. The MCP2 resistance is declining — consistent with C5 high-alkali glass aging.

### June 2025: Mixed MCP glass confirmed
Cathal Sweeney confirmed from Incom documentation that LAPPD #64 contains **one MCP of C14 glass (low-alkali) + one MCP of C5 glass (high-alkali)**. MCP2 is likely the C5 glass, explaining its degradation.

Deployment plan discussion as of May 2025 noted LAPPD #64 had low event rate (confirmed in Feng 2026 data) and ongoing ACDC issues. ACDC 24 laser testing (November 2025, David Dueñas, DocDB 6478) showed **4 strips dead** connected to ACDC 24, which has known faults.

### Key design finding: Trigger card components
March 26, 2024: Initial inspection of LAPPD #40's trigger card (which LAPPD #64 shares the same design) found multiple missing components. This was initially alarming but the board is an earlier layout version. U15 chip was confirmed missing regardless.

---

## Notes for Future Work

- Incom testing documents for LAPPD #64 have not yet been ingested.
- The June 2023 hardware problem was chip U405 coming free from its ground pad (LVHV failure, 0V readback despite commanded voltage).
- The temporary removal January 30, 2025 was due to intermittent ACDC detection issues and ongoing mixed-frame data causing monitoring toolchain crashes.
- Incom testing documents for LAPPD #64 have not yet been ingested.
