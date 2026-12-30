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
| Deployment period | March 2024 – July 2025 |
| Deployment position | **Upper right** in multi-LAPPD running (confirmed in Feng 2026 Fig. 7.34) |
| Status | **Active through end of 2025 beam year** |

---

## History and Deployment

LAPPD #58 was first deployed in ANNIE in **March 2024** as part of the transition to multi-LAPPD running, alongside LAPPDs #64 and #39. It operated continuously through **July 2025**:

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

## Notes for Future Work

- Incom testing documents for LAPPD #58 have not yet been ingested.
- Further characterization of the temperature–performance relationship (photocathode QE vs. gain vs. collection efficiency) is needed.
- LAPPD #58 is expected to continue as a primary ANNIE detector.
