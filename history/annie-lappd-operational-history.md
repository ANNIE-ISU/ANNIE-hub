# ANNIE LAPPD Operational History

*Extracted from ANNIE Slack (#lappd-sc, #shift, #sciboone_hall, #general, 2016–2026) and Feng 2026 dissertation. Compiled December 2026.*

---

## Overview

The ANNIE experiment has deployed Large-Area Picosecond Photodetectors (LAPPDs) in its water Cherenkov tank at SciBooNE Hall (Fermilab, BNB). This document records the chronological operational history of each LAPPD unit, with an emphasis on deployment experiences, failure modes, maintenance actions, and lessons learned. It is intended to serve future operators as a guide to recurring issues and best practices.

This document covers the full arc of ANNIE LAPPD work: from the R&D and commissioning phase (2016–2022) that produced the first-ever underwater LAPPD deployment, through all operational eras in the ANNIE tank.

**Units deployed (in order of first deployment):**
- LAPPD #40 (high-alkali C5 glass) — March 2022–December 2023; returned to Incom
- LAPPD #63 — June 2022–late 2023; ACDCs failed; retired
- LAPPD #64 (mixed C5/C14 glass) — June 2022 on/off through early 2025
- LAPPD #39 (high-alkali C5 glass) — April 2024–January 2026; MCP2 shorted; retired
- LAPPD #58 (low-alkali C14 glass) — May 2024–present; longest continuous deployment
- LAPPD #151 (high-alkali) — July 2025–October 2025; removed for maintenance

**Surfboard slot assignments (Feng 2026):**
| Slot | Position | LAPPD (primary) |
|------|----------|-----------------|
| 1 | Lower-left | #39 |
| 2 | Center | #64 |
| 3 | Upper-right | #58 |

---

---

## Era 0: R&D, Integration, and Commissioning (2016–2022)

The first LAPPD deployment in a physics detector anywhere in the world required six years of continuous work: developing bespoke electronics, inventing a waterproof packaging concept (the PAL — Packaged ANNIE LAPPD), iterating through multiple hardware generations, and commissioning the system step by step from individual chips to full in-water operation. This era is documented here in full because the challenges encountered and solved form the foundation of all subsequent operational knowledge.

### ANNIE Phase I and Early LAPPD Planning (2016–2018)

ANNIE's Phase I deployment at SciBooNE Hall (Fermilab) established the site infrastructure: VME crates, beam-synchronized trigger electronics, water system, and shift operations. The BNB neutrino beam at Fermilab had been running since the MiniBooNE era, and SciBooNE Hall provided the water Cherenkov tank that would become ANNIE's physics detector.

The LAPPD (Large-Area Picosecond Photodetector) technology, developed at Argonne National Laboratory and commercialized by Incom Inc., promised centimeter-scale position resolution and ~50 ps timing in a 20×20 cm² format — transformative capabilities for a water Cherenkov detector. ANNIE became the first experiment to commit to deploying LAPPDs in a real physics environment.

The **#lappd-sc** (LAPPD Slow Control) Slack channel was created in September 2018 for "ANNIE LAPPD Slow Control board development," marking the formal beginning of the hardware program.

### ACDC Electronics Development and First SciBooNE Tests (2019–2020)

The ACDC (Analog Capture and Digitization Circuit) was the custom readout board designed to instrument ANNIE's LAPPDs. Each ACDC contains five PSEC4 analog sampling chips, each with 32 channels operating at 10.24 GSa/s and 256 deep samples (yielding a ~25 ns capture window per trigger). The companion ACC (ACDC Controller Card) handles communications and timing distribution.

By 2019, early ACDC boards were being tested at SciBooNE Hall alongside the main ANNIE DAQ, and the team began characterizing cables and planning the system layout for the full detector.

In **September 2020**, the QE map of LAPPD #63 was processed by Bernhard Rotter (UK team), and planning began for the first physical panel deployment. A key early decision was to test the waterproof housing with the bottom slot first (greater pressure), to validate water-tightness before committing to live electronics.

On **October 26, 2020**, the LAPPD waterproof housing was lowered into the ANNIE tank for the first time — an empty housing, deployed through the mail slot in the tank lid, to validate the mechanical fit and sealing. The team called this a *"historic moment."* Fermilab access approvals (HA documents) were obtained from Michelle, Raymond Lewis, Josh Frieman, and Anna at PPD/ND. A parallel HA for future LAPPD swaps was also approved at this time.

### First Laser Pulses in the Dark Box (November 2020)

In **November 2020**, the team achieved a critical milestone: the first laser pulses read out from LAPPD #40 using the PSEC readout in the Lab 6 dark room. This confirmed the full signal chain — laser → LAPPD window → MCP photoelectron multiplication → stripline pickup → ACDC digitization → computer. David Greenshields (University of Warwick/Incom) provided firmware support for ACDC commissioning remotely throughout this period.

Detailed PSEC calibration work followed in **December 2020**: pedestal measurements (per-cell pedestals required for all 256 PSEC cells), signal injection tests, and verification of LAPPD #40 operation at 950 V across each MCP with 50 V across the photocathode-to-MCP gap. The ACDC firmware required careful initialization of clock and timing signals; operating without an external PPS signal caused subtle synchronization issues that would recur in various forms throughout ANNIE's operational history.

### ToolDAQ Integration and RPi Infrastructure (January–April 2021)

ANNIE's DAQ was built around the **ToolDAQ** framework (developed by B. Richards, University of Warwick), and integrating the LAPPD stream required careful software engineering alongside the hardware work.

On **January 19, 2021**, the Raspberry Pi LAPPD slow control software was installed and 100 events were successfully taken in ToolDAQ — the first digitized LAPPD data captured within the ANNIE software framework.

In **February 2021**, the LVHV (Low Voltage / High Voltage) board was integrated into the bench-top test setup. The LVHV consolidates the power delivery, slow control, and signal routing for the entire LAPPD subsystem, delivering high voltage to the MCPs and low voltage to the ACDC boards through a single waterproof cable entry.

**LAPPD #40 was delivered to Lab 6 (Fermilab) on April 16, 2021**, beginning the full integration phase where all system components — LAPPD, trigger board, analog pickup board, two ACDC cards, LVHV board, and RPi — would be assembled and tested together.

On **April 12, 2021**, a key software milestone: "Successfully readout an ACDC card with two RPis in ToolDAQ!" — confirming that the multi-board readout scheme would work.

By **May 19, 2021**, the team had confirmed possession of LAPPDs #40, #58, #63, #25, and #31 at Fermilab, providing a pool of units for commissioning.

### Waterproof Cable Grounding Challenges (May–June 2021)

The transition from bench-top (open-air) to deployed-in-water operation required the signals, power, and ground connections to pass through a 7-meter waterproof cable (Falmat cable with MacArtney connectors on the wet end, Amphenol connectors on the dry end). This introduced a new failure mode that would occupy the team for months.

When the ACDC boards were powered through the waterproof cable, the ground reference at the ACDC was elevated relative to the surface ground by approximately **270 mV** (rising to ~400 mV with both ACDCs and HV on simultaneously). This "ground offset" caused the LVDS communication chips (which require precise differential voltage levels) to fail intermittently, and in some cases damaged ACC ports.

Investigation revealed that:
- The Falmat cable had non-negligible resistance on both power and ground conductors
- With two ACDCs and HV ramped, the total ground lift was ~400 mV — large enough to violate LVDS voltage margins
- An ACC port (#2) failed during load testing, taking ACDC #25 out of service

David Greenshields provided firmware v3 (synchronous ACC-ACDC communications at 40 Mbps) with improved timing robustness. Electronics were shipped to the UK (Warwick) test stand for parallel firmware development, allowing hardware changes and firmware fixes to proceed concurrently across two continents.

### PAL Assembly and Full System Integration (July–October 2021)

By July 2021, the full cable pinout was documented in a shared Google Spreadsheet (high-density waterproof cable pinout, Amphenol/MacArtney connectors), and the **LAPPD System Manual** was created as a Google Doc (July 16, 2021) — a comprehensive reference for the LAPPD assembly, operation, and cable routing.

In **August 2021**, LAPPD #40 was powered to its operating voltage of **2310 V** in the Lab 6 dark box and operated with both ACDC cards. Self-trigger commissioning proceeded through September:

- August 10: LVHV schematic finalized; beam gate signal design confirmed (AC-coupled LVDS path with DC-coupled backup)
- August 18: LAPPD #40 successfully ramped to 2310 V (operating voltage from resistive divider spreadsheet)
- **October 8, 2021**: First successful self-trigger with beam gate in ACDC firmware v.a310 — laser pointed at strip 12 on the LAPPD, self-trigger signal arriving ~8 ns after laser signal. This validated the core trigger chain.

October also saw completion of the Fermilab Safety documentation (ORC, SOP, ES&H approvals) for laser operation at SciBooNE Hall — a prerequisite for deploying any optical fiber or laser into the ANNIE tank area.

### LVHV Board Bring-Up and Final Commissioning (November 2021)

The two production LVHV boards for LAPPD #40 (designated #1 and #2) arrived at Fermilab on **November 4, 2021** and underwent intensive testing:

- **November 3, 2021**: Both boards passed a 22-hour burn-in test at 2400 V (exceeding operating voltage) with HV readback within 1–3% accuracy. This was the longest continuous powered test to date.
- **November 7, 2021**: LVDS communication failure traced to wrong LVDS chip voltage: the SY58605U chips required 2.5 V but were receiving 1.8 V. Corrected by Paul Stucky (UC Davis) with reworked components.
- **November 10, 2021**: **First successful data taking over the full 7-meter waterproof cable with both ACDC boards detected** — 20,000+ acquisitions taken; both ACDCs confirmed functional.

The waterproof cable communications test on November 10 was a turning point: for the first time, the complete system (ACC → LVHV → 7m waterproof cable → ACDC → LAPPD) worked as an integrated unit, end-to-end.

### Beam Gate Signal Resolution (December 2021)

One final major obstacle remained before deployment: the beam gate signal path through the LVHV board. The beam gate (a timing pulse synchronized with BNB spill arrivals) had to be transmitted through the same waterproof cable bundle as the LVDS communications, raising concerns about cross-talk and signal integrity.

The original AC-coupled beam gate path was found to introduce periodic noise that the ACDC misinterpreted. After extensive signal tracing and board rework by Paul Stucky and Bernhard Rotter:

- **December 17, 2021**: "We've got beam gate going through the fully remediated cable!" — the DC-coupled beam gate path (implemented via a 0R resistor bypass on the LVHV board) worked cleanly.
- **December 18, 2021**: Full system operated with LAPPD powered; laser confirmed through the complete waterproof cable system; trigger board signal captured in ACDC data.

By **January 11, 2022**, Amanda Weinstein wrote: *"Data taking with the complete system is starting to almost look routine!"* — signaling that the system had crossed from development to operations.

On **January 14, 2022**, the team measured the **first transit time spread with the full system** — a key performance metric that showed the LAPPD timing resolution was preserved through the ACDC readout chain.

### Housing Assembly and Water Testing (February–March 2022)

The last phase before deployment was qualifying the complete PAL (Packaged ANNIE LAPPD) assembly for underwater operation:

- **February 7, 2022**: Overnight soak test of the waterproof housing (empty) confirmed zero humidity ingress. "Inside is as dry as dust."
- **February 21, 2022**: LAPPD #40 was sealed inside the waterproof housing. The housing included the LAPPD, trigger board, analog pickup board, two ACDC cards (ACDCs #23 and #30), LVHV board, leak sensor, silica gel desiccant packets, and two humidity/temperature monitors.
- **March 1, 2022**: Housing sealed with all slow-control instrumentation; leak sensor verified functional (single drop of water caused immediate resistance change in breakout box monitoring).
- **March 2, 2022**: LAPPD #40 in its sealed housing was submerged in a bucket (portable dark box filled with water) at Lab 6, with an LED in front. Data was successfully taken. This was **the first time an LAPPD had ever been operated underwater** — anywhere. Amanda Weinstein confirmed: *"BTW, this is the first time an LAPPD has been operated under water….ever."*

Transportation to SciBooNE Hall began March 3, 2022. The LAPPD module required two people to lower: one carried the housing, one managed the cables.

A test deployment using a spare (empty) housing confirmed that the mechanical clearances inside the ANNIE tank were acceptable, with washers added to increase the standoff from the PVC panel mount to allow water circulation for cooling.

### First Deployment in the ANNIE Tank (March 29–30, 2022)

After six years of R&D and over a year of full-system integration, LAPPD #40 was **deployed in the ANNIE tank on March 29–30, 2022** — the first LAPPD ever operated inside a physics neutrino detector.

Pre-deployment verification included slow control checkout, temperature monitoring calibration, salt bridge resistance verification, and DAQ integration with the full ANNIE trigger chain. The deployment required multiple teams working in coordination: hardware at SciBooNE Hall, remote DAQ support, and slow control monitoring.

The housing was lowered through the mail slot in the ANNIE tank lid, bolted to the PVC panel, and the waterproof cables routed up and out to the breakout box and DAQ rack on the main floor.

By **April 11–14, 2022**, LAPPD #40 was confirmed taking data with beam, with beam-on runs showing measurably higher rates than beam-off runs — confirming detection of neutrino-induced interactions.

On **April 15, 2022**, Matt Wetstein announced in #general: ***"first neutrinos ever seen on an LAPPD."*** This milestone marked the successful conclusion of the R&D phase and the beginning of ANNIE's physics program with LAPPD detectors.

---

---

## Era 1: First LAPPD Light (March 2022 – May 2022)

LAPPD #40 was the first to be deployed in ANNIE Phase II, arriving at SciBooNE Hall in late March 2022. The first successful deployment was **March 29–30, 2022**. On **April 15, 2022**, Matt Wetstein announced in #general: *"first neutrinos ever seen on an LAPPD."* This represented a milestone for the field.

Operational difficulties began almost immediately. LAPPD #40 repeatedly stopped taking data throughout May–June 2022, primarily due to DAQ instability. The DAQ toolchain was still being developed and configuration of the multi-LAPPD system required iteration.

**ACDCs:** #40 was assigned ACDC 23 (top) and ACDC 30 (bottom), confirmed in February 2023 Slack discussions.

---

## Era 2: Three-LAPPD Configuration (June 2022 – November 2023)

LAPPDs #63 and #64 were prepared at SciBooNE Hall in early 2023. Final pre-deployment testing took place in February 2023. LAPPD #64 was assigned breakout box bb4v2 (IP 192.168.163.88) and LAPPD #63 was assigned bb1. LAPPD #63's ACDCs were confirmed as 33 (top) and 27 (bottom).

### LAPPD #64 LVHV Failure — March 2023

In March 2023, LAPPD #64 suffered an LVHV failure: voltage could be commanded but read back as 0V. Investigation identified that chip U405 had come free from its ground pad. LAPPD #64 was removed on **March 23, 2023**. LAPPD #63 was reinstalled in its place. Testing in the dark room confirmed LAPPD #64 worked outside the water (suggesting a transient or in-situ connection issue). After bucket testing at SciBooNE in late March, LAPPD #64 was redeployed on **June 1, 2023**, beginning the first true three-LAPPD configuration (LAPPDs #40, #63, #64).

### SANDI I Installation — March 2023

The SANDI neutron detector was installed March 14–16, 2023. All LAPPDs were powered off during tank filling.

### LAPPD #40 Aging Confirmed — July 2023

By June 2023, LAPPD #40 was already showing dramatically fewer events. By **July 21, 2023**, the contrast was stark: LAPPD #40 got only ~2 events per period while LAPPD #64 saw ~9,500 and LAPPD #63 saw ~29. This confirmed the high-alkali C5 glass MCP aging that is now understood theoretically (Feng 2026). Historical comparison by Yue Feng showed event rates declining between June 2022 (run 3828, 1055 events/5 hours) and later runs (run 4441, 752 events/5.75 hours).

A contributing factor was mis-configured thresholds: LAPPD #40's settings were applied to all three LAPPDs, since each LAPPD has a unique optimal threshold depending on gain.

### Clock/Timing Infrastructure — July 2023

A second ACC jumper was installed July 28, 2023, significantly improving PPS stability. Amanda Weinstein noted (July 31) that 3–5% of PPS events were off by a single 3.125 MHz clock tick. The second ACDC on LAPPD #64 was identified as "way off all the time — clearly broken" (timing sense). This evolved into what Feng 2026 characterizes as the "post-July 2023 random missing ACDC ticks" correction applied during data analysis.

### Gains at Recommended Operating Point (August 2023)

From DocDB 4302 (August 2023):
| LAPPD | Gain @ ROP |
|-------|-----------|
| #40 | 6.4 × 10⁶ |
| #39 | 9.1 × 10⁶ |
| #58 | 7.0 × 10⁶ |
| #63 | 2.4 × 10⁶ |
| #64 | 12.6 × 10⁶ |

### LAPPD #40 Removal and Inspection — September–December 2023

By September 2023, LAPPD #40 could no longer see the laser at its nominal voltage of 2350V; signal appeared only 50–80V above nominal. MCP2 showed 100V monitoring fluctuations. The backplate was removed September 21, revealing rust and salt deposits on external surfaces. Dark box tests in October confirmed: nothing visible at nominal; laser only at 2400–2430V. MCP resistances: MCP1 = 9.36 MΩ, MCP2 = 10.3 MΩ (not yet drastically degraded, but trending).

LAPPD #40 was handed off to Albert for disassembly and shipment on **December 7, 2023**. Final MCP measurement showed MCP1 ≈ 2 MΩ (Incom value: 12.4 MΩ), non-linear — clearly degraded. LAPPD #40 was confirmed shipped to Incom on **January 4, 2024**.

### Year-End Inspection (November–December 2023)

LAPPDs #63 and #64 were removed November 30, 2023 for inspection:
- **LAPPD #63**: Heavily rusted; visible salt deposits; screws rusted.
- **LAPPD #64**: Mostly fine; minor corner corrosion; one lost screw.

MCP resistances measured December 6, 2023:
- LAPPD #63: MCP1 ≈ 39.92 MΩ (Incom: 34.8), MCP2 ≈ 8.71 MΩ (Incom: 7.8)
- LAPPD #64: MCP1 = 13.83 MΩ (Incom: 13.1), MCP2 = 2.98 MΩ (Incom: 4.1)

LAPPD #64's ACDCs were fixed by cutting and reseating cable ends.

---

## Era 3: Four-Way Rotation with #39 and #58 (2024)

### LAPPD #63 ACDC Failures — January 2024

LAPPD #63 had both ACDCs with blown fuses upon return from inspection. ACDC 33 was repaired; ACDC 27 (bottom) blew fuses multiple times. It was eventually replaced with the spare ACDC recovered from LAPPD #40. Despite this, LAPPD #63 continued to have issues and did not return to regular operation.

### LAPPD #64 Redeployment — February 2024

LAPPD #64 underwent bucket test preparation in late January 2024 with a new salt bridge (dry resistance ~11 MΩ). It was deployed to the tank on **February 9, 2024**. Timing improved significantly after swapping ACDC cables: run 4736 showed "perfect, no frequent reset problem and no drift."

### LAPPD #39 and #58 Lab Preparation — March–April 2024

Work on LAPPDs #39 and #58 proceeded through spring 2024:
- March 11: LAPPD #39 trigger board replaced by Albert; pogo pin connection fixed; laser seen.
- March 13: LAPPD #58 two pogo pins replaced; one diode reconnected.
- March 25–26: Discussion with Incom's David Greenshields about LAPPD #64's missing ACDC ticks (22–30% frequency).
- March 26: Inspection of LAPPD #40's trigger card — multiple missing components discovered (card was an earlier board version).
- March 26: LAPPD #63 trigger board salvaged and repaired by Albert.

### LAPPD #39 First Deployment — April 2024

LAPPD #39 required three attempts to deploy:
- **April 4, 2024**: Initial attempt failed due to 3.3V power issue.
- **April 9, 2024**: Second attempt failed (loose cable in 3V3 line or loose terminal block in LVHV).
- **April 16, 2024**: Successfully deployed! DAQ configuration: ID 0 = LAPPD #64, ID 1 = LAPPD #39.

LAPPD #39 was confirmed working in tank April 18 but had intermittent connectivity from April 29. It was removed **May 1, 2024** due to connector problems.

New CAT6A connectors were installed on LAPPD #39's waterproof cables; stress tests passed. LAPPD #39 redeployed **May 8, 2024**.

### LAPPD #58 First Deployment — May 2024

LAPPD #58 was deployed **May 15, 2024**. Nominal settings: HV = 2400V, VRef = 2.992V, DAC0 = 1.233, DAC1 = 1.222.

Three LAPPDs in tank from May 16: LAPPD #64 (Board 0, ACC1), LAPPD #39 (Board 4, ACC1), LAPPD #58 (Board 2, ACC13 — separate ACC).

### Summer 2024 Operations

LAPPDs #39, #58, and #64 operated through summer 2024, punctuated by multiple maintenance cycles:
- May 17–20: LAPPD #64 trigger board communication lost; BoB swap; removed May 20.
- May 20–28: Only LAPPDs #39 and #58 running; ACC swap resolved connectivity. LAPPD #64 redeployed May 28.
- June 2024: LAPPD #64 HV monitoring fluctuating; power cycle June 25 helps temporarily.
- July 2: LAPPD #39 trigger board issue; removed.
- **July 3**: Inspection reveals LAPPD #39 acrylic window is bent.
- July 16: LAPPD #39 trigger board fixed by Albert; go-ahead given to assemble LAPPD #151 for future deployment.
- July 31: LAPPD #39 successfully redeployed.

### LAPPD #151 Dark Room Testing — August 2024

LAPPD #151 underwent dark room characterization August 15–21, 2024, including force trigger data at ND 2.4–3.0 and self-trigger mode. Event displays looked good.

### SANDI II Deployment — September 2024

SANDI II was deployed September 26, 2024.

### Post-Power-Outage Recovery — October 2024

A prolonged power outage (~1.5 days) caused issues for both LAPPD #39 and #58:
- LAPPD #39 lost communication.
- LAPPD #58 LV reads −6V after the outage.
- LAPPD #58 removed October 4; works fine in lab.
- **October 7**: LAPPD #58 redeployed. Position in surfboard measured.

The LAPPD #58 LV readback failure pattern — fails in cold tank water, works fine after removal to warm lab — is consistent with a thermal sensitivity of the LVHV electronics. Marvin Ascencio confirmed in Slack (October 29): "LAPPD 58 returned to normal after two hours of LV being off." This became a recognized pattern requiring controlled ramp-up procedures (500V steps).

### Three-LAPPD Recovery — November–December 2024

After months of instability, all three LAPPDs (#39, #58, #64) were simultaneously taking beam data by **December 11, 2024** — the first confirmed three-LAPPD beam view after LAPPD #40's retirement. LAPPD #64's threshold was lowered to recover its signal (DAC settings tuned).

LAPPD #39 was removed December 17 after repeated HV issues (mixed data frames at high voltage); investigation found this was a data rate issue, not purely HV-specific.

---

## Era 4: Toward Four LAPPDs (2025)

### LAPPD #39 Extended Testing — January 2025

January 2025 saw systematic testing of LAPPD #39 at multiple HV values (0V, 2250V, nominal). Cathal Sweeney identified that the data-taking rate depends on trigger threshold (not HV), suggesting an overall data rate issue rather than an HV-specific problem. The VME toolchain crashed January 6 (CTC/beam signal issue); Yue Feng resolved it by rebooting crate 3.

LAPPD #39 was redeployed **January 30, 2025** while LAPPD #64 was removed for investigation. LAPPD #39's salt bridge resistance dropped to 40 kΩ almost immediately (below threshold).

### PMT Rotation Discovery — April 2025

A significant systematic effect was discovered in April 2025: tilted/rotated PMTs in the ANNIE tank. Johann Martyn noticed anomalous charge distributions in pre-SANDI data. Noah Goehlke found visible flipped PMTs in SANDI II deployment photos (September 2025) and earlier in SANDI I photos (March 13, 2023). This effect had been present since the original detector installation.

The fix implemented in Feng 2026 is to rotate PMTs by 53° in the Monte Carlo simulation. This is documented in [lappd.md](../detector/lappd.md).

### LAPPD #39 Recurrent Trigger Board Issues — April 2025

After successful redeployment April 11, LAPPD #39's trigger board began misbehaving by April 14. Cathal identified I2C chip communication issues on the LVHV — specifically, the PIC I2C lines staying high/low when unpowered, only fixable by physically unplugging the trigger board. Albert worked on the LVHV; LAPPD #39 was redeployed April 28.

### Corrosion Testing — March–April 2025

Stainless steel 316 locking sleeves were soaked in 1× Gd-water solution at 60°C. Results showed strong water discoloration and visible rust. The ANNIE team investigated alternative materials.

### LAPPD #39 Pogo Pin Failure — March 2025

As a "final check" before redeployment in March 2025, Cathal beep-tested from bridge board through to trigger board for each of 28 strips. **8 of 28 strips showed no continuity** — likely due to misaligned pogo pins. LAPPD #39 was taken back to Albert for repair.

### LAPPD #39 Photocathode Continuity Test — April 2025

Beep testing from indium seal to photocathode:
- LAPPD #151: continuous beep (healthy)
- LAPPD #64: intermittent (likely probe contact)
- **LAPPD #39: no continuity** (problem confirmed)

### LAPPD #151 First Deployment Attempts — May–July 2025

- **May 27, 2025**: First deployment of LAPPD #151. No data taken; PPS only intermittent; trigger threshold readback shows −7V after 10–15 minutes. Removed same day.
- **June 4, 2025**: Second attempt. Same ACDC detection issue as LAPPD #39: one board not detected past a certain insertion depth.
- **July 3, 2025**: **Successfully deployed!** Both boards detected. LAPPD #151 began operational data-taking.
  - Initial threshold: 17 mV → raised to 25 mV (July 4), then 30 mV (July 7) to prevent toolchain crashes from excess event rate.

LAPPD #151's trigger board output amplitude was approximately half that of LAPPD #39 (~150 mV vs ~300 mV), requiring offline processing adjustments.

LAPPD #39 was redeployed the same day (July 3), creating the first four-LAPPD deployment period in ANNIE history (LAPPDs #39, #58, #64, #151).

### LAPPD #64 Composition Clarified — June 2025

Cathal confirmed from Incom documentation that LAPPD #64 contains **one MCP of each glass type** (C14 low-alkali + C5 high-alkali). MCP2 is likely the C5 glass, which explains its gradual degradation. MCP2 resistance evolution: Incom value 4.1 MΩ → December 2023: 2.98 MΩ → April 2025: 3.34 MΩ. The degradation is slower than LAPPD #40 (pure C5) but ongoing.

LAPPD #151 was confirmed to also be high-alkali (C5) glass, which predicts aging.

### SANDI III Deployment — September 2025

SANDI III was deployed September 9, 2025, with a Gd-water fill. Removed September 17.

### LAPPD #151 Removed for Maintenance — October 2025

LAPPD #151 was removed October 20, 2025. David Dueñas reported (November 2025, DocDB 6478) that laser testing showed **4 strips dead on ACDC 24**, which has known issues.

### LAPPD #39 Final Failure — January 2026

LAPPD #39 was removed from the tank January 9, 2026. MCP resistances measured January 13:
- MCP1 = 15.32 MΩ (normal range)
- **MCP2 = 80 Ω — shorted**

Amanda Weinstein: *"RIP LAPPD 39, we hardly knew ye."*

The plan: cannibalize LAPPD #39's electronics, initiate an Incom RMA, and acquire LAPPD #43 from Joe Pastika for Albert to prepare as a replacement.

As of January 2026, only LAPPD #58 is operating in the tank.

---

## Common Failure Modes and Lessons Learned

### 1. MCP Resistance Aging (High-Alkali C5 Glass)

The most fundamental long-term failure mode is MCP resistance reduction in high-alkali (C5) glass substrates, driven by water interaction with alkali ions. LAPPD #40 showed catastrophic aging over ~18 months; LAPPD #64 (one C5 MCP) shows slower degradation; LAPPD #151 (fully C5) may face similar aging.

**Monitoring practice:** Measure MCP resistance at incoming inspection and at each maintenance window. Compare to Incom reference values. Resistance significantly below Incom spec or non-linear (resistance vs. voltage) indicates active aging.

**Low-alkali C14 glass** (LAPPD #58, one MCP in #64) does not show this aging.

### 2. LVHV Thermal Sensitivity — LV Readback Failures

Multiple LAPPDs show a recurring pattern: **LV reads back incorrect values (e.g., −6V) in the cold tank water but works fine in the warm lab.** This is a thermal sensitivity of the LVHV electronics.

**Symptoms:** SC monitoring shows LV values of −1 or −6V; salt bridge may also appear anomalous.

**Standard fix:** 
1. Power off LV; leave power relays on to warm electronics for ~2 hours.
2. Ramp HV in 500V steps (not all at once).
3. Never fast-ramp; "clicking" sounds during fast ramp = discharge risk.

This pattern was clearly demonstrated for LAPPDs #39 and #58, and was part of Marvin Ascencio's standard documentation.

### 3. Trigger Board I2C Communication Loss

LAPPD #39 suffered repeated trigger board communication failures (trigger threshold readback shows −7V). Root causes identified included:
- Loose power connector on trigger board
- I2C lines staying at wrong levels when unpowered (fixed only by physically unplugging)
- Ground wire connection (gentle tug to reseat resolved one instance)

**Standard fix:** Reseat power connector on trigger board; if persisting, remove LAPPD from tank and have Albert inspect LVHV.

### 4. ACDC Detection Failures

Multiple LAPPDs showed one ACDC not being detected, often intermittently. Known causes:
- Cable connector issues (RJ45 crimp region, patch panel to ACC connection)
- Poor WP (waterproof) cable to ACC contact
- Needed: cut and reseat cable ends

LAPPD #64 had the most chronic version, related to its mixed-frame data causing monitoring toolchain crashes.

**Standard fix:** Power cycle BoB; if that fails, access hall and check WP cable connections at patch panel. Cut and reseat cable ends as needed.

### 5. Salt Bridge Aging and Thermal Effects

The salt bridge resistance serves as the primary water ingress diagnostic. Expected operating resistance: several MΩ when fresh; resistance drops with age and temperature.

LAPPDs #39 and #58 both triggered hard shutdowns due to salt bridge resistance falling below set limits. In many cases these were false alarms due to:
- Thermal effects (resistance decreases with temperature)
- Set limits too close to operating range

**Best practice:** Set salt bridge resistance alarm limit well below (not close to) the typical operational value. Document baseline resistance at each deployment. LAPPD #58 operated with 92 kΩ salt bridge resistance in some periods.

### 6. Pogo Pin Alignment

The pogo pins connecting the bridge board to the trigger board are a consistent failure point. LAPPD #39 had 8 of 28 strips with no continuity in March 2025 due to pogo pin misalignment.

**Best practice:** Always beep-test all 28 strip connections before sealing a PAL for deployment.

### 7. HV Ramp Rate

Fast HV ramping can cause clicking sounds (discharge) and trigger issues. 

**Best practice:** Ramp in steps of ≤500V. Confirm reading is stable at each step before continuing.

### 8. Stainless Steel Corrosion in Gd-Water

Stainless steel 316 locking sleeves showed significant corrosion in 1× Gd-water at 60°C accelerated testing (March–April 2025). Screws also corrode inside the ANNIE tank (documented on LAPPD #63 heavily, minor on #64).

**Best practice:** Use alternative fastener materials; inspect and replace corroded hardware at each maintenance window.

### 9. ACDC Insertion Depth Failure (LAPPD #151 Issue)

During LAPPD #151 deployment attempts in May–June 2025, one ACDC would stop being detected once the assembly reached a certain insertion depth. This appears related to cable tension or connector geometry at that depth.

**Investigation note:** Cathal Sweeney documented this is similar to what was seen with LAPPD #39. Root cause may be LVHV RJ45/LVDS circuit.

### 10. ID Mapping Confusion

The DAQ assigns ID numbers to LAPPDs in the data stream and in the slow control, and these have changed multiple times as LAPPDs were swapped:
- Early: ID 0 = center (LAPPD #40 → #64), ID 1 = bottom left, ID 2 = upper right (#63)
- Mid-2023+: ID 0 = LAPPD #64 (data), ID 1 = LAPPD #39 (data), ID 2 = LAPPD #58 (data) [but slow control used different numbering]
- Late 2024–2025: Multiple reassignments

Yue Feng implemented a CSV configuration in `LAPPDLoadStore` (October 2025) to map ACC ID to Incom serial number for a given run number, resolving this confusion for analysis.

**Best practice:** Document LAPPD-to-slot-to-ACC-ID assignments in the run log spreadsheet at each deployment change.

---

## Deployment Summary Table

| Period | Active LAPPDs | Notes |
|--------|--------------|-------|
| Mar 2022 – Jun 2022 | #40 only | First neutrinos on LAPPD; DAQ instability |
| Jun 2022 – Mar 2023 | #40, #63, #64 | SANDI I installation Mar 2023 |
| Mar 2023 | #40, #63 | #64 removed (LVHV failure, chip U405) |
| Jun 2023 – Sep 2023 | #40, #63, #64 | Three LAPPDs; #40 aging confirmed |
| Sep–Dec 2023 | #63, #64 | #40 removed; heavy aging |
| Jan–Feb 2024 | #64 only | #63 retired (ACDC failures); #40 shipped to Incom |
| Feb–Apr 2024 | #64 only | SANDI I ended; preparing #39, #58 |
| Apr 2024 | #64, #39 | #39 first deployment (third attempt) |
| May 2024–Jan 2025 | #64, #39, #58 | Three new LAPPDs; multiple maintenance events |
| Jan–May 2025 | #39, #58 | #64 removed Jan 30; returned later |
| May 2025 | #39, #58, #64 | #64 periodically back |
| May 27, 2025 | (#39, #58) | #151 first deployment attempt; immediate failure |
| Jun–Jul 3, 2025 | #39, #58 | #151 second attempt (Jun 4) also fails |
| Jul 3, 2025 – Oct 2025 | #39, #58, #64, #151 | **First four-LAPPD era** |
| Oct 2025 – Jan 2026 | #39, #58 | #151 removed (ACDC 24 issues); #64 out |
| Jan 2026+ | #58 only | #39 dead (MCP2 short 80 Ω); #151 in maintenance |

---

## Key Personnel

| Person | Role |
|--------|------|
| Matt Wetstein (mattw) | PI, Iowa State; major decisions, final deployment approvals |
| Amanda Weinstein | PI, ISU; analysis oversight, operational decisions |
| Julie He | FNAL grad student; primary LAPPD hardware integration, Lab 6 test stand, waterproof housing assembly and deployment 2020–2022 |
| Yue Feng | Grad student, ISU; data processing, event building, timing analysis |
| Cathal Sweeney | Onsite crew lead; most day-to-day LAPPD operations 2023–2026 |
| Marvin Ascencio Sosa | Onsite crew; LAPPD operations, DAQ |
| Albert Risco-Irrizarry (Albert) | Hardware technician; trigger boards, pogo pins, LVHV repairs |
| Mustafa Kandemir (mustafa.kandemir) | Onsite crew; hall access, deployments |
| Stephen Doran (sdoran) | Event building |
| Eli Huber (eliwbh) | LAPPD #151 characterization |
| David Dueñas | LAPPD #64 and #151 laser testing 2025 |
| David Greenshields | Incom; ACDC missing ticks discussion |
| Paul Hackspacher | Incom; threshold/gain discussions |

---

## Glossary

| Term | Definition |
|------|-----------|
| PAL | Packaged ANNIE LAPPD: complete waterproof module = LAPPD assembly + pickup board + trigger board + 2 ACDCs + LVHV + salt bridge |
| LVHV | Low-Voltage/High-Voltage control board inside PAL |
| ACDC | Analog Conditioning and Digitizing Card (30 channels, PSEC4 chips) |
| BoB | Breakout Box: dry-side electronics interface |
| ACC | ACDC Carrier Card: rack-mounted host for ACDCs |
| SC Pi / RPi | Raspberry Pi running slow control for each LAPPD |
| Salt bridge | Ionic conductivity monitor across LAPPD window; resistance indicates water ingress |
| PPS | Pulse Per Second timing reference |
| ROP | Recommended Operating Point (HV setting) |
| C5 glass | High-alkali MCP substrate; subject to water-induced aging |
| C14 glass | Low-alkali MCP substrate; aging-resistant |
| ID mapping | DAQ assignment of board ID number to physical LAPPD; changed multiple times |

