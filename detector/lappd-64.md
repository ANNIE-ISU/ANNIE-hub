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
| MCP substrate | Not specified in Feng 2026 (expected low-alkali based on production timeline) |
| ANNIE PAL designation | PAL with LAPPD 64 |
| Initial deployment | June 2023 (with hardware problems) |
| Primary deployment | March 2024 – July 2025 |
| Deployment position | **Center** (slot 2) in multi-LAPPD running |
| Status | **Primary LAPPD** through end of 2025 beam year (temporarily removed early 2025) |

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

## Notes for Future Work

- Incom testing documents for LAPPD #64 have not yet been ingested.
- The nature of the June 2023 hardware problems is not documented in Feng 2026; legacy ANNIE documentation may provide context.
- The reason for the temporary removal in early 2025 (with LAPPD #39) is not documented in Feng 2026.
