---
title: "LAPPD #151"
domain: detector
tags: [lappd, mcp, photon-detection, lappd-151]
links_to:
  - detector/lappd.md
  - detector/photon-detection-system.md
last_updated: "2026-12-30"
sources:
  - "Feng, Yue. Integration and Performance of Large Area Picosecond Photodetectors in the Accelerator Neutrino Neutron Interaction Experiment. Iowa State University PhD Dissertation, January 2026."
---

# LAPPD #151

**Domain:** Detector  
**Links to:** [LAPPD Overview](lappd.md) · [Photon Detection System](photon-detection-system.md)  
**Last updated:** 2026-12-30

---

## Identity

| Field | Value |
|-------|-------|
| Incom serial number | #151 |
| MCP substrate | High-alkali **C5 glass** (confirmed June 2025) — aging expected |
| Assembly started | July 2024 (Albert given go-ahead) |
| Arrived at Lab 6 | January 2023 (dark room) |
| First deployment | July 3, 2025 (second attempt; May 27 and June 4 attempts failed) |
| Oct 2025 removal | Removed October 20, 2025 for ACDC 24 investigation |
| Status | In lab for maintenance; ACDC 24 issues under investigation |

---

## Deployment

LAPPD #151 was deployed on **July 3, 2025**, operating alongside LAPPDs #39, #58, and potentially #64 — the **first four-LAPPD simultaneous deployment** in ANNIE.

Its late entry into the Feng 2026 dataset means individual performance was not characterized in detail in that dissertation. The serial number #151 indicates a substantially later Incom production batch than the other ANNIE LAPPDs (#39–#64), potentially incorporating manufacturing improvements.

Matt Wetstein confirmed July 2023 that **LAPPD #151 is a Generation II device** (confirmed in Slack July 17, 2023).

---

## Operational History (from Slack)

*Source: ANNIE #lappd-sc, #shift, #sciboone_hall channels, 2023–2025.*

### Arrival and early preparation
- **January 2023**: LAPPD #151 arrived at Lab 6 dark room.
- **July 17, 2023**: Matt confirmed LAPPD #151 is a **Gen II device**.
- **July 16, 2024**: Albert given go-ahead to assemble LAPPD #151 PAL, using available ACDCs and trigger boards.

### Dark room characterization — August 2024
Force trigger data taken August 15–21, 2024, at ND 2.4–3.0 and ND 4.7 filter settings. Self-trigger data also taken. Event displays looked good.

### GPS timing tests — November 2024
GPS timing tests planned for the week of November 25, 2024 (with Sijith Edayath), pushing deployment to late November.

### LAPPD #151 motor system — November 2024
Marvin Ascencio confirmed the positioning motor system was working (November 8, 2024): moves up/down/left/right via Arduino. Motor control code updated to avoid re-compiling for each movement.

### Crosstalk scan — December 2024
Crosstalk scan data taken December 13, 2024 at four positions (p1–p4). Data path: 

### Strip scan — May 2025
Self-trigger strip scan (Cathal Sweeney, May 14, 2025): all strips working except expected dead channels near edges. **Trigger board output amplitude ~150 mV** — approximately half the amplitude of LAPPD #39's output (~300 mV). This required offline processing adjustments.

Ports at the ends of strips 26–28 on side 1 appear dead (confirmed by Eli Huber, May 13).

### First deployment attempt — May 27, 2025 (FAILED)
LAPPD #151 deployed but could not take data:
- PPS only intermittent
- No data events
- Trigger threshold readback shows −7V after 10–15 minutes
- Removed same day

### Second deployment attempt — June 4, 2025 (FAILED)
Same ACDC detection issue as LAPPD #39: **one board not detected past a certain insertion depth**. The issue appears related to LVHV RJ45/LVDS circuit.

Inspection (Albert, June 16): **HV pads on PCB appear fractured** (possibly scratched by pin).

### Successful deployment — July 3, 2025
Both boards detected. Threshold tuning required:
- Initial: 17 mV → raised to 25 mV (July 4; 17 mV caused excessive events, DAQ halts)
- Raised to 30 mV (July 7; toolchain crashes at 25 mV)

### October 20, 2025: Removed for maintenance
LAPPD #39 redeployed same day. LAPPD #151 taken to lab for ACDC investigation.

### ACDC 24 laser testing — November 2025 (DocDB 6478)
David Dueñas (November 18, 2025, DocDB 6478): Laser tests show **4 strips dead**, all connected to ACDC 24. ACDC 24 has known faults.

### January 2026: Amanda's priority list
Amanda Weinstein listed LAPPD #151 as priority #2 (after LAPPD #176) for the upcoming maintenance period (January 22, 2026). LAPPD #176 is a new device not yet documented in Feng 2026.

### MCP resistances
From LAPPD #151 incoming data (November 2023):
- MCP1 = 19.06 MΩ (Incom reference: 15.7 MΩ)
- MCP2 = 14.52 MΩ (Incom reference: 13.2 MΩ)

Both higher than Incom reference values (possible measurement method difference). No significant degradation observed yet, but high-alkali glass aging is expected over time.

### High-alkali glass — aging risk
Cathal Sweeney confirmed in June 2025 that **LAPPD #151 is high-alkali (C5 glass)**, the same substrate that caused LAPPD #40's catastrophic aging. ANNIE team is monitoring MCP resistance carefully.

---

## Notes for Future Work

- ACDC 24 issues under active investigation (November 2025 laser tests confirmed 4 dead strips). Repair or replacement needed before next deployment.
- Deployment slot in four-LAPPD configuration: ID 0 = bottom-left, ID 1 = upper-right (#58), ID 2 = center (#39) — #151 likely in remaining slot.
- Aging monitoring: MCP resistance measurements should be taken at each maintenance window and compared to November 2023 baseline.
- Incom incoming testing documents (QE maps, gain uniformity) not yet ingested.
- LAPPD #176 is a new device prioritized alongside #151 for the 2026 beam year (from Amanda Weinstein January 2026 priority list).
