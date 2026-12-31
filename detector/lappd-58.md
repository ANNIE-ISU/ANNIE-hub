---
title: "LAPPD #58"
domain: detector
tags: [lappd, mcp, photon-detection, lappd-58, c14-glass, aging, temperature]
links_to:
  - detector/lappd.md
  - detector/photon-detection-system.md
last_updated: "2026-12-30"
sources:
  - "Feng, Yue. Integration and Performance of Large Area Picosecond Photodetectors in the Accelerator Neutrino Neutron Interaction Experiment. Iowa State University PhD Dissertation, January 2026."
---

# LAPPD #58

**Domain:** Detector  
**Links to:** [LAPPD Overview](lappd.md) · [Photon Detection System](photon-detection-system.md)  
**Last updated:** 2026-12-30

---

## Identity

| Field | Value |
|-------|-------|
| Incom serial number | #58 |
| MCP substrate | Low-alkali **C14 glass** |
| ANNIE PAL designation | PAL with LAPPD 58 |
| Deployment period | May 2024 – present (longest continuous ANNIE LAPPD deployment) |
| Deployment position | **Upper right** in multi-LAPPD running (confirmed in Feng 2026 Fig. 7.34) |
| Status | **Active through end of 2025 beam year** |

---

## History and Deployment

LAPPD #58 was first deployed in ANNIE in **May 2024** as part of the transition to multi-LAPPD running, alongside LAPPDs #64 and #39. It operated through **at least January 2026** (with brief interruptions for maintenance):

| Period | Runs | Events | PoT (×10²⁰) | Config |
|--------|------|--------|-------------|--------|
| 2024.3–2024.5 | 4763–4810 | 248,296 | 0.493 | LAPPDs 64, **58**, 39 |
| 2024.5–2024.7 | 4810–4965 | 659,998 | 0.801 | LAPPDs 64, **58**, 39 (MRD malfunctioning) |
| 2024.10–2025.2 | 5081–5328 | 517,529 | 0.775 | LAPPDs 64, **58**, 39, SANDI II |
| 2024.12–2025.7 | 5329–5668 | 1,853,069 | 2.374 | LAPPDs 64, **58**, 39, 151 |

During January–February 2025, LAPPDs #64 and #39 were temporarily removed, leaving LAPPD #58 as the **sole active LAPPD** for that sub-period within runs 5081–5328, concentrating the highest-statistics single-LAPPD data onto #58.

In three-LAPPD running (from late 2024), the three surfboard slots correspond to: center (slot 2), lower left (slot 1), and upper right (slot 3). LAPPD #58 occupied the **upper right position**, as confirmed explicitly in Feng 2026, Ch. 7 (Fig. 7.34 labels "upper right LAPPD 58").

---

## MCP Substrate: C14 Low-Alkali Glass

LAPPD #58 uses **C14 glass** for its MCP substrates — a low-alkali composition developed specifically to address the aging problems observed with the earlier C5 glass. The reduced alkali content minimizes outgassing within the vacuum envelope, protecting both the ALD emissive coating and the photocathode.

**LAPPD #58's deployment in ANNIE provides the first in-situ confirmation that C14 glass eliminates rapid gain aging in a running neutrino experiment.**

---

## In-Situ Performance

### No Aging Observed

The event rate per PoT for LAPPD #58, monitored from March 2024 through July 2025, shows **no statistically significant downward trend**. This directly contrasts with LAPPD #40 (C5 glass), which lost all sensitivity within roughly 14 months of deployment.

This validates the C14 substrate improvement under real operating conditions with continuous neutrino beam exposure, real photon flux, and genuine detector environmental conditions.

### Temperature Correlation

A distinct **temperature dependence** of LAPPD #58's performance was identified in Feng 2026. The event rate per PoT is **inversely correlated with the LAPPD housing temperature**:

| Temperature | Event rate per PoT |
|-------------|--------------------|
| ~17 °C | ~6.5 × 10⁻¹⁶ |
| ~21 °C | ~5.5 × 10⁻¹⁶ |

This ~15% drop over a 4 °C rise is **recoverable** — when temperature returns to lower values, performance recovers. This distinguishes temperature effects from aging (which is irreversible).

**Operational implication:** Maintaining stable, low (~17 °C) temperatures near LAPPD housings will maximize sensitivity during future running.

---

## Shadowing Studies

LAPPD #58 is the subject of detailed shadowing studies in Feng 2026, Ch. 7 (§7.3, Figs. 7.32–7.38), specifically for the upper right deployment position:

- The **upper right LAPPD** has **weak shadowing** from inner structure compared to center and lower-left positions.
- High-multiplicity (high-m) events cluster in the expected low-shadow region of the muon topology map, validating the shadowing analysis.
- A systematic absence of events at X < 0.6 m (left part of tank) is attributed to MRD paddle inefficiency at the left side, not LAPPD sensitivity.
- The qualitative agreement between MC shadowing maps and data supports the framework for future CC0π reconstruction.

---

## Significance

1. **First in-situ confirmation** that C14 low-alkali glass MCPs prevent aging in a deployed neutrino experiment — a direct input to future LAPPD procurement.
2. **Temperature sensitivity discovery**: ~15% performance variation with 4 °C temperature change is a new operational constraint.
3. **Highest-statistics single-LAPPD dataset** in ANNIE (through 2025 beam year).
4. **Demonstrated reliability** across two full beam years without hardware failure.

---


---

## Operational History (from Slack)

*Source: ANNIE #lappd-sc, #shift, #sciboone_hall channels, 2024–2026.*

### Lab preparation — February–May 2024
- **March 13, 2024**: Two pogo pins replaced; one disconnected diode fixed.
- **April 22, 2024**: Trigger board testing — perfect coincidence between injected signal and trigger output in all channels.
- **May 15, 2024**: First deployment! Nominal settings: HV = 2400 V, VRef = 2.992 V, DAC0 = 1.233, DAC1 = 1.222.

### Three-LAPPD configuration — May 2024
From May 16, 2024, three LAPPDs were in the tank:
- LAPPD #64 (Board 0, ACC1)
- LAPPD #39 (Board 4, ACC1)
- **LAPPD #58 (Board 2, ACC13 — separate ACC)**

LAPPD #58 was placed on a separate ACC (ACC13) from LAPPDs #39 and #64.

### October 2024: Power outage recovery
After a prolonged power outage (~1.5 days), LAPPD #58 LV reads −6V. Removed October 4; works fine in lab 6.

**Diagnosis of LV readback failure (thermal sensitivity):** The LVHV electronics show a temperature-dependent LV readback failure — works at warm lab temperatures, fails in cold tank water. Marvin Ascencio confirmed: *"LAPPD 58 returned to normal after two hours of LV being off."*

**Standard recovery procedure:**
1. Power off LV, leave power relays on for ~2 hours (to warm electronics).
2. Ramp HV in 500V steps.
3. Nominal settings: HV = 2400V (or 2550V in some periods), VRef = 2.992V, DAC0 = 1.233, DAC1 = 1.222.

LAPPD #58 redeployed **October 8, 2024**.

### October 22, 2024: 12V cable resoldering
The 12V cable to the breakout box needed resoldering. LAPPD #58 briefly offline.

### Continuous deployment record
Cathal Sweeney confirmed September 16, 2025: LAPPD #58 had been deployed continuously since **May 15, 2024**, except for a ~2 week period during the beam shutdown. This is the longest continuous deployment of any ANNIE LAPPD.

### Recurring salt bridge alarms
The salt bridge resistance showed gradual aging and thermal variation, triggering hard shutdowns on multiple occasions:
- Multiple instances in late 2024, 2025, and early 2026.
- These were typically thermal effects (resistance drops with temperature), not water leaks.
- Humidity inside the housing remained low throughout.
- Fix: Set salt bridge resistance alarm limit well below (not close to) the typical operating value.

### January 2026: Intermittent data issues
LAPPD #58 showed intermittent data-taking failures in early January 2026. Salt bridge resistance dropped near-zero (reported January 8, 2026), but no water ingress confirmed. Status as of February 2026: operational.

### ACDC assignments
From November 2021 Slack discussions — LAPPD #58 was assigned ACDC 23 (top) and ACDC 30 (bottom) **after LAPPD #40's retirement** (these were LAPPD #40's original ACDCs). Swapped order worked from December 2024 onward.

### Strips 18 and 19
In run 5154 (December 2024), these neighbouring strips each give a signal at only one end:

| | Side 0 | Side 1 |
|---|---|---|
| Strip 18 | No signal | Works |
| Strip 19 | Works, with an echo | No signal |

- **Not simply swapped channels.** With a swap, the two working ends would show nearly the same pulse sizes, as normal strips do (correlation about 0.95). Here it is 0.60.
- **Echo.** Pulses on strip 19, side 0, have a second bump about 3.5 ns later at roughly 60% of the height. This is consistent with reflection from a disconnected far end. The location of the break is not known.
- **For analysis:** flag both strips. Neither can give a position from the time difference between its ends.

See [LAPPD Waveform Cleaning](../software/lappd-waveform-cleaning.md).

### Strip ends and reflections
From run 5154, using pulses that arrive before the trigger pickup, with LAPPD #39 for comparison:

- **Side 1 pulses are wider.** Full width at half height is about 2.05 ns on side 1 and 1.65 ns on side 0, on nearly every strip that works at both ends. On LAPPD #39 both sides give 1.56 ns. Side 1 pulses are usually lower (by up to about 20%), but their area is equal or slightly larger, so charge is not being lost there.
- **Echo on side 0.** A second bump of about 20% of the pulse height arrives about 3–4 ns after the pulse. Its delay changes with position along the strip as expected for a reflection from the side 1 end. LAPPD #39 shows no comparable echo. The delay suggests that the reflection happens roughly 1 ns beyond the end of the strip, in the connection or readout. This is an estimate.
- **Strip 7 is weak on side 0:** pulse area is about 0.54 of side 1, compared with 0.85–1.0 on other strips. Side 1 shows an inverted echo of about 20%, consistent with a bad connection at the side 0 end.
- **Edge strips:** strip 2 has little signal on side 0, strips 27–28 have little on side 1, and strip 1 has too few pulses to judge. LAPPD #39 similarly lacks strips 1–2 on side 0 and 27–28 on side 1.

### DAC threshold settings
Default thresholds changed over time for optimal performance:
- May 2024 initial: DAC0 = 1.233, DAC1 = 1.222, VRef = 2.992V
- May 2025 documented: DAC0 = 1.223, DAC1 = 1.230, VRef = 2.981V
- Single channel threshold: typically 20–25 mV (raised to 25 mV in December 2024)

---

## Notes for Future Work

- Incom testing documents for LAPPD #58 have not yet been ingested.
- Further characterization of the temperature–performance relationship (photocathode QE vs. gain vs. collection efficiency) is needed.
- LAPPD #58 is expected to continue as a primary ANNIE detector.
