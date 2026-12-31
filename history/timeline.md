# ANNIE LAPPD Chronological Timeline

*A timestamped narrative of significant LAPPD hardware events, deployments, failures, and milestones. Sources: ANNIE Slack export (2016–March 2026), Feng 2026 dissertation, ANNIE DocDB. Not a transcript — compiled from primary sources and edited for clarity.*

---

## 2016–2018: ANNIE Phase I and Early Planning

**2016 — ANNIE Phase I commissioning at SciBooNE Hall**
ANNIE Phase I established the site infrastructure at Fermilab's SciBooNE Hall: VME crates, beam-synchronized trigger electronics, water system, and shift operations. This laid the foundation for eventual LAPPD integration.

**2018-09 — #lappd-sc channel created**
The dedicated Slack channel "ANNIE LAPPD Slow Control board development" was opened in September 2018, marking the formal beginning of the electronics development program. Early conversations covered ACDC design philosophy, PSEC4 chip behavior, and cable planning.

---

## 2019–2020: ACDC Development and First Hardware

**2019 — Early ACDC commissioning at SciBooNE Hall**
Early prototype ACDC (Analog Capture and Digitization Circuit) boards were brought to SciBooNE Hall alongside the main ANNIE DAQ for first characterization. Each ACDC houses five PSEC4 analog sampling chips — 32 channels each at 10.24 GSa/s, 256 deep cells — providing the ~25 ns capture window that ANNIE's LAPPDs require.

**2020-09-25 — QE map of LAPPD #63 processed**
Bernhard Rotter (UK team) processed the quantum efficiency map of LAPPD #63 from Incom data. This was part of the incoming characterization of the first pool of ANNIE LAPPDs: #25, #31, #40, #58, #63.

**2020-10-23 — Planning for panel deployment; bottom-first decision**
Team discussions settled on testing the bottom surfboard slot first (highest water pressure) to validate the waterproof housing seal before committing live electronics. Health and safety (HA) documents were submitted to Fermilab PPD/ND (approved by Michelle, Raymond Lewis, Josh Frieman, and Anna).

**2020-10-26 — LAPPD #40 assembled with pickup board**
Julie Mundet and Marnick completed assembly of LAPPD #40 with its stripline pickup board in preparation for Lab 6 testing.

**2020-10-29 — Waterproof housing deployed in ANNIE tank (empty fit test)**
An empty waterproof housing was lowered through the mail slot in the ANNIE tank lid — the first time any LAPPD hardware had entered the ANNIE tank. The team described this as a "historic moment." The test confirmed that the housing fit the PVC panel mount and that cables could be routed through the available path to the surface.

**2020-11-22 — First laser pulses from LAPPD #40 in dark box**
In the Lab 6 dark room, the first laser pulses were successfully read out from LAPPD #40 using the PSEC analog readout. David Greenshields (University of Warwick/Incom) provided firmware support remotely. This confirmed the complete signal chain: laser → LAPPD window → MCP photoelectron multiplication → stripline pickup → ACDC digitization → computer.

**2020-12 — PSEC calibration and operating voltage characterization**
Detailed calibration of LAPPD #40 commenced: per-cell pedestals for all 256 PSEC cells, signal injection tests, and measurement of optimal operating conditions. LAPPD #40 was initially operated at 950 V across each MCP with 50 V across the photocathode-to-MCP gap.

---

## 2021: Full System Integration

**2021-01-19 — First LAPPD data in ToolDAQ**
The Raspberry Pi LAPPD slow control software was installed and 100 events were successfully taken in the ANNIE ToolDAQ framework — the first digitized LAPPD data captured within ANNIE's own software stack.

**2021-02 — LVHV board bench testing**
The LVHV (Low Voltage / High Voltage) board — which consolidates power delivery, slow control, and signal routing for the entire LAPPD subsystem through a single waterproof cable — was integrated into the bench-top test setup for the first time.

**2021-03-25 — LAPPD #31 successfully powered up with LVHV**
LAPPD #31 was used as an early test subject for LVHV board bring-up, achieving successful controlled HV ramp with LVHV board monitoring.

**2021-04-12 — Two-RPi ToolDAQ readout confirmed**
"Successfully readout an ACDC card with two RPis in ToolDAQ!" — confirming that the multi-board readout scheme (each LAPPD requires two ACDC boards, managed via a shared ACC) was viable in the ANNIE software framework.

**2021-04-16 — LAPPD #40 delivered to Lab 6 (Fermilab)**
LAPPD #40 arrived at Lab 6, beginning the full integration phase where all system components — LAPPD, trigger board, analog pickup board, two ACDC cards, LVHV board, and RPi — would be assembled and tested together.

**2021-05 — Waterproof cable grounding challenges discovered**
When ACDC boards were powered through the 7-meter Falmat waterproof cable for the first time, the ground reference at the ACDC was elevated ~270 mV above surface ground, rising to ~400 mV with both ACDCs and HV simultaneously active. This "ground lift" was large enough to violate LVDS voltage margins on communication chips, causing intermittent failures and destroying one ACC port (ACC port #2 failed, taking ACDC #25 out of service). Investigation and redesign of the ground path occupied the team for weeks.

**2021-05-19 — LAPPD inventory confirmed**
LAPPDs in possession confirmed: #40, #58, #63, #25, #31. This provided the pool of units available for the full commissioning program.

**2021-06 — ACC/ACDC firmware v3; UK test stand established**
David Greenshields provided firmware v3 with synchronous ACC-ACDC communications at 40 Mbps and improved timing robustness to address the grounding issues. Electronics were shipped to the University of Warwick test stand, allowing hardware changes and firmware fixes to proceed concurrently across two continents.

**2021-07-15/16 — LAPPD cable pinout documented; System Manual created**
The full pinout of the Falmat waterproof cables (Amphenol dry-side, MacArtney wet-side) was documented in a shared spreadsheet. The LAPPD System Manual was created as a Google Doc — the definitive reference for LAPPD assembly, operation, and cable routing.

**2021-08-03 — LAPPD #40 operated at full voltage (2310 V) in dark box**
LAPPD #40 was successfully powered to its design operating voltage of 2310 V (from the resistive divider calculation) in the Lab 6 dark box with both ACDC cards operating. This was the first full-voltage operation of a complete LAPPD unit.

**2021-08-18 — Trigger board self-fire and beam gate chain characterized**
The LAPPD trigger board's self-trigger output was characterized on the oscilloscope, and the beam gate signal path (AC-coupled LVDS from LVHV board) was confirmed functional. The full trigger chain — beam gate in → LVHV → trigger board → ACDC — was traced end to end.

**2021-10-08 — First beam-gate-triggered LAPPD data**
"Laser pointed at strip 12 on an actual LAPPD, recorded with triggermode 5 (self-trigger with beamgate) in ACDC firmware v.a310." The self-trigger signal arrived ~8 ns after the laser pulse. This validated the beam-gate trigger chain: the system could record LAPPD data time-stamped to beam spill arrivals.

**2021-10-20 — Fermilab deployment checklist created**
The team created a formal checklist for deploying LAPPDs at SciBooNE Hall, covering safety approvals, laser permits, DAQ configuration, slow control verification, and cable routing — a prerequisite for Fermilab engineering review sign-off.

**2021-11-04 — LVHV boards pass 22-hour burn-in test; shipped to Fermilab**
Production LVHV boards #1 and #2 (for LAPPD #40) passed a 22-hour continuous burn-in test at 2400 V — exceeding operating voltage — with HV readback within 1–3% accuracy. The boards were shipped to Fermilab the same day.

**2021-11-05 — Beam returned at BNB**
The BNB beam returned after a long Fermilab outage, re-opening the possibility of beam-synchronized LAPPD commissioning tests at SciBooNE Hall.

**2021-11-07 — LVDS 2.5 V chip bug discovered and fixed**
A fundamental LVHV board design error was found: the SY58605U LVDS communication chips required 2.5 V but were receiving 1.8 V from the LVHV power rail. Paul Stucky (UC Davis) reworked the boards with the correct supply voltage. This fix resolved the remaining communication failures over the waterproof cable.

**2021-11-10 — First successful data taking over full waterproof cable**
Both ACDC boards (confirmed as #24 and #28 in this initial test) were detected and communicating through the full 7-meter waterproof cable system. 20,000+ acquisitions were taken. This was the pivotal end-to-end system test: for the first time, the complete chain (ACC → LVHV → 7m WP cable → ACDC → LAPPD) worked as an integrated unit.

**2021-12-17 — Beam gate through fully remediated cable**
"We've got beam gate going through the fully remediated cable!" — the DC-coupled beam gate path (implemented via a 0Ω resistor bypass on the LVHV board) worked cleanly without the cross-talk that had plagued earlier AC-coupled attempts.

**2021-12-18 — Full system laser test through waterproof cable**
The complete system operated with LAPPD powered and laser delivering light; trigger board signal captured in ACDC data routed through the full WP cable assembly. All system elements confirmed functional end-to-end.

---

## 2022: First Deployment and First Neutrinos

**2022-01-11 — "Data taking almost routine"**
Amanda Weinstein: "Data taking with the complete system is starting to almost look routine!" — signaling the system had crossed from development to operations.

**2022-01-14 — First transit time spread measurement**
The team measured the transit time spread with the full system — a key LAPPD performance metric confirming that timing resolution was preserved through the ACDC readout chain.

**2022-02-07 — Overnight soak test passes; housing confirmed dry**
An empty waterproof housing was soaked overnight and inspected. Interior humidity: "dry as a bone." This greenlit the assembly of live electronics into the housing.

**2022-02-21 — LAPPD #40 assembled into waterproof housing**
LAPPD #40 was sealed inside the stainless steel waterproof housing with its full complement of electronics: trigger board, analog pickup board, ACDC cards #23 and #30, LVHV board, leak sensor, silica gel desiccant packets, and two humidity/temperature monitors. This completed the first PAL (Packaged ANNIE LAPPD) assembly.

**2022-03-01 — Housing sealed with instrumentation**
The housing was sealed with all slow-control instrumentation verified: leak sensor confirmed functional (a single drop of water caused immediate resistance change in the breakout box monitoring), humidity monitors reading correctly, salt bridge resistance verified.

**2022-03-02 — First underwater operation of an LAPPD (bucket test)**
LAPPD #40, sealed in its waterproof housing, was submerged in a bucket of water (functioning as a portable dark box) at Lab 6, with an LED in front. Data were successfully taken. Amanda Weinstein confirmed: *"BTW, this is the first time an LAPPD has been operated under water….ever."* This was a world-first milestone for LAPPD technology.

**2022-03-04 — Fit test with spare housing; washers added**
A test deployment using a spare (empty) housing confirmed mechanical clearances inside the ANNIE tank were acceptable with 2–3 mm washers added to increase standoff from the PVC panel mount, allowing water circulation for thermal management.

**2022-03-29 — LAPPD #40 first deployment in the ANNIE tank**
After six years of R&D and over a year of full-system integration, LAPPD #40 was deployed in the ANNIE tank at SciBooNE Hall — the first LAPPD ever operated inside a physics neutrino detector. Pre-deployment verification included slow control checkout, temperature calibration, salt bridge resistance measurement, and DAQ integration with the full ANNIE trigger chain.

**2022-04-11–14 — LAPPD #40 taking data with beam**
LAPPD #40 was confirmed operating in-tank with beam. By April 14, beam-on runs showed measurably higher rates than beam-off runs — confirming detection of neutrino-induced interactions.

**2022-04-15 — "First neutrinos ever seen on an LAPPD"**
Matt Wetstein announced in #general: *"first neutrinos ever seen on an LAPPD."* This milestone marked the successful conclusion of the R&D phase and the beginning of ANNIE's physics program with LAPPD detectors.

**2022-05–06 — DAQ instability; iterative LAPPD #40 fixes**
LAPPD #40 repeatedly stopped taking data throughout May–June 2022, primarily due to DAQ toolchain instability. The multi-LAPPD DAQ configuration required iteration as multiple teams gained experience with the full system.

---

## 2023: Three-LAPPD Configuration

**2023-02 — LAPPDs #63 and #64 prepared for deployment**
Pre-deployment testing for LAPPDs #63 and #64 took place at SciBooNE Hall in February 2023. LAPPD #64 was assigned breakout box bb4v2 (IP 192.168.163.88) and LAPPD #63 assigned bb1. LAPPD #63 ACDCs confirmed as 33 (top) and 27 (bottom).

**2023-03-14–16 — SANDI I neutron detector installed**
The SANDI neutron capture detector was installed inside the ANNIE tank March 14–16. All LAPPDs were powered off during tank work and filling.

**2023-03-23 — LAPPD #64 removed: LVHV chip lifted off pad**
LAPPD #64 suffered an LVHV failure (voltage commanded but reading back as 0V). Post-removal inspection identified chip U405 had lifted off its ground pad. The board was reworked and the LAPPD retested in the dark room — it worked outside water, suggesting the failure was mechanical (pad contact sensitive to thermal cycling in the tank).

**2023-06-01 — LAPPD #64 redeployed; first true three-LAPPD configuration**
After bucket testing at SciBooNE, LAPPD #64 was redeployed June 1, creating the first simultaneous three-LAPPD deployment: LAPPDs #40, #63, and #64 all operating in the ANNIE tank.

**2023-07-21 — LAPPD #40 aging confirmed by rate comparison**
Event rate comparison made the aging unmistakable: LAPPD #40 ~2 events/period vs. LAPPD #64 ~9,500 and LAPPD #63 ~29. This confirmed the high-alkali C5 glass MCP aging mechanism theorized in the LAPPD literature: alkali ions migrating under sustained HV in the presence of water vapor cause permanent reduction of MCP secondary emission yield. Historical Feng 2026 analysis showed a consistent decline from June 2022 onward.

**2023-07-28 — Second ACC jumper installed; PPS stability improved**
A second ACC jumper (providing a redundant PPS reference signal) was installed, significantly reducing timing jitter. Amanda Weinstein noted that 3–5% of PPS events had been off by a single 3.125 MHz clock tick — a systematic that became the "post-July 2023 random missing ACDC ticks" correction in Feng 2026 data analysis.

**2023-08 — Gains measured at Recommended Operating Point (DocDB 4302)**
Gains at ROP measured: LAPPD #40 = 6.4×10⁶; LAPPD #39 = 9.1×10⁶; LAPPD #58 = 7.0×10⁶; LAPPD #63 = 2.4×10⁶; LAPPD #64 = 12.6×10⁶.

**2023-09-21 — LAPPD #40 backplate removed; rust and salt deposits found**
MCP2 had been showing 100 V monitoring fluctuations. Physical inspection revealed rust and salt deposits on the housing external surfaces. Dark box tests in October confirmed the signal was visible only 50–80 V above nominal voltage — gain was near zero at operating point.

**2023-11-30 — LAPPDs #63 and #64 removed for year-end inspection**
LAPPD #63: heavily rusted, visible salt deposits, corroded screws. LAPPD #64: mostly fine, minor corner corrosion, one lost screw. MCP resistances measured December 6: LAPPD #63 MCP2 at 8.71 MΩ (Incom: 7.8 MΩ — relatively healthy); LAPPD #64 MCP2 at 2.98 MΩ (Incom: 4.1 MΩ — slightly below original spec). LAPPD #64 ACDCs fixed by cutting and reseating cable ends.

**2023-12-07 — LAPPD #40 handed off for disassembly; final MCP measurement**
MCP1 measured at ~2 MΩ (Incom incoming: 12.4 MΩ), non-linear — characteristic of heavily aged C5 glass. LAPPD #40 was confirmed shipped to Incom January 4, 2024 for investigation and eventual refurbishment.

---

## 2024: LAPPD #39 and #58 Era

**2024-01 — LAPPD #63 ACDC failures; unit retired**
Both ACDCs on LAPPD #63 had blown fuses upon return from inspection. ACDC 33 was repaired; ACDC 27 blew fuses repeatedly and was eventually replaced with a spare recovered from LAPPD #40. Despite repairs, LAPPD #63 did not return to regular operation and was effectively retired.

**2024-02-09 — LAPPD #64 redeployed with new salt bridge**
After bucket test preparation in late January (new salt bridge dry resistance ~11 MΩ), LAPPD #64 was redeployed. Timing improved significantly after swapping ACDC cables: run 4736 showed "perfect, no frequent reset problem and no drift."

**2024-03–04 — LAPPDs #39 and #58 Lab preparation**
LAPPD #39 trigger board replaced by Albert; pogo pin connection fixed; laser response confirmed. LAPPD #58 two pogo pins replaced; one diode reconnected. Both units made ready for first deployment.

**2024-04-16 — LAPPD #39 first successful deployment** *(after two failed attempts)*
First attempt April 4 failed due to a 3.3V power issue. Second attempt April 9 failed due to a loose cable in the LVHV terminal block. Third attempt April 16 succeeded: DAQ configured as ID 0 = LAPPD #64, ID 1 = LAPPD #39, both communicating.

**2024-05-01 — LAPPD #39 removed for connector repair; redeployed May 8**
Intermittent connectivity from April 29 led to removal. New CAT6A connectors were installed on the waterproof cables; stress tests passed. LAPPD #39 successfully redeployed May 8.

**2024-05-15 — LAPPD #58 first deployment**
LAPPD #58 deployed to the ANNIE tank. Nominal settings: HV = 2400V, VRef = 2.992V, DAC0 = 1.233, DAC1 = 1.222. Three LAPPDs now in tank from May 16: #64 (Board 0, ACC1), #39 (Board 4, ACC1), #58 (Board 2, ACC13).

**2024-06–07 — Rotation of LAPPDs #39, #58, #64 through maintenance cycles**
Multiple maintenance cycles through summer 2024: LAPPD #64 trigger board communication lost (May 17–20; BoB swap); ACC swap resolved connectivity issues; LAPPD #64 HV monitoring fluctuations in June (power cycle temporarily helped). LAPPD #39 trigger board issue required removal in July; inspection found a bent acrylic window.

**2024-07-03 — LAPPD #39 acrylic window found bent**
Post-removal inspection of LAPPD #39 found the acrylic front window visibly bent. This was a first observation of this failure mode; the window was replaced. Concurrently, go-ahead was given to begin assembling LAPPD #151 for future deployment.

**2024-08-15–21 — LAPPD #151 dark room characterization**
LAPPD #151 underwent dark room testing at Lab 6, including force-trigger and self-trigger mode. Event displays showed good signal quality. The unit was placed in the deployment queue.

**2024-09-26 — SANDI II deployed**

**2024-10-07 — LAPPD #58 LV readback failure pattern identified**
Following a ~1.5-day power outage, LAPPD #58 showed −6V LV readback. This was traced to a thermal sensitivity in the LVHV electronics: the board works normally in warm lab conditions but fails in the cold tank water. Standard recovery: power off LV, leave power relays on to warm electronics for ~2 hours, then ramp HV in 500V steps. This became a documented procedure after Marvin Ascencio confirmed the pattern (October 29): "LAPPD 58 returned to normal after two hours of LV being off."

**2024-12-11 — Three-LAPPD beam view restored**
LAPPDs #39, #58, and #64 all taking beam data simultaneously — the first confirmed three-LAPPD beam view after LAPPD #40's retirement. LAPPD #64 threshold was lowered to recover its signal (DAC settings tuned).

---

## 2025: Toward Four LAPPDs

**2025-01-30 — LAPPD #39 redeployed; salt bridge resistance drops immediately**
After systematic testing at multiple HV values in January (Cathal Sweeney identified the data-rate-dependent threshold issue), LAPPD #39 was redeployed. Salt bridge resistance dropped to 40 kΩ almost immediately — below the alarm threshold. Investigation continued.

**2025-03 — LAPPD #39 pogo pin failure: 8 of 28 strips dead**
Pre-deployment beep-testing (strip continuity from bridge board to trigger board) showed 8 of 28 strips with no continuity — likely misaligned pogo pins. LAPPD #39 returned to Albert for repair. Established best practice: always beep-test all 28 strips before sealing a PAL.

**2025-04 — PMT rotation systematic effect discovered**
Johann Martyn noticed anomalous charge distributions in pre-SANDI data. Noah Goehlke found visible flipped PMTs in SANDI II deployment photos (and earlier in SANDI I photos from March 2023). The effect had been present since original detector installation. Feng 2026 fix: rotate PMTs by 53° in Monte Carlo simulation.

**2025-04-11–28 — LAPPD #39 recurrent trigger board I2C issues**
After successful redeployment April 11, LAPPD #39's trigger board began misbehaving by April 14: I2C chip communication failed (PIC I2C lines staying at wrong levels when unpowered, fixable only by physically unplugging the trigger board). Albert reworked the LVHV; LAPPD #39 redeployed April 28.

**2025-05-27 — LAPPD #151 first deployment attempt: failed**
First deployment of LAPPD #151 — no data taken. PPS only intermittent; trigger threshold readback showed −7V after 10–15 minutes. Removed same day.

**2025-06-04 — LAPPD #151 second deployment attempt: failed**
Same ACDC detection issue as LAPPD #39: one board not detected past a certain insertion depth. Removed.

**2025-06 — LAPPD #64 composition clarified**
Cathal confirmed from Incom documentation that LAPPD #64 contains one MCP of each glass type: C14 low-alkali (no aging) + C5 high-alkali (aging). MCP2 is likely the C5 glass, explaining its gradual resistance decline (Incom: 4.1 MΩ → December 2023: 2.98 MΩ → April 2025: 3.34 MΩ). LAPPD #151 also confirmed as fully C5 (high-alkali), predicting eventual aging.

**2025-07-03 — LAPPD #151 successfully deployed; first four-LAPPD period begins**
Third attempt succeeded. Both ACDC boards detected and communicating. LAPPD #39 was redeployed the same day, creating the first ever four-LAPPD simultaneous deployment in ANNIE: LAPPDs #39, #58, #64, and #151. Initial threshold for #151 at 17 mV → raised to 25 mV (July 4), then 30 mV (July 7) to prevent toolchain crashes from excess event rate.

**2025-09-09–17 — SANDI III deployed and removed**

**2025-10-20 — LAPPD #151 removed for maintenance**
LAPPD #151 removed. Subsequent laser testing (David Dueñas, DocDB 6478, November 2025) showed 4 strips dead on ACDC 24, which had known pre-existing issues.

---

## 2026 (through March)

**2026-01-09 — LAPPD #39 final removal**
LAPPD #39 removed from tank after repeated HV and connectivity issues. MCP resistances measured January 13: MCP1 = 15.32 MΩ (normal); **MCP2 = 80 Ω (shorted)**. Amanda Weinstein: *"RIP LAPPD 39, we hardly knew ye."* Plan: cannibalize electronics for spares, initiate Incom RMA, acquire LAPPD #43 from Joe Pastika for replacement.

**2026-01 — LAPPD #176 identified as next acquisition target**
Discussions began about LAPPD #176 as the next unit to acquire from Incom. As of January 2026, only LAPPD #58 is operating in the ANNIE tank.

**2026-03-06 — Latest Slack export entry**
*(Slack export ends here; subsequent history not yet captured.)*

---

*Last updated: December 2026. Gap: March 2026 – December 2026 not covered. Future updates: feed Incom testing documents per LAPPD; fill Slack gap with fresh export; add LAPPD #43/#176 acquisition and deployment history.*
