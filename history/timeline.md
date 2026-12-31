# ANNIE LAPPD Chronological Timeline

A detailed, timestamped narrative of the ANNIE LAPPD program, synthesized from Slack conversations, DocDB records, and shift logs. Entries capture the substance of ongoing work — engineering decisions, debugging campaigns, milestones, and operational events — rather than raw correspondence.

---

## 2016–2019: Foundations and Early R&D

**2016 — Project inception and LAPPD #9 acquisition**
ANNIE Phase I ran without LAPPDs, using only PMTs in the ANNIE water tank at SciBooNE Hall (SB-10). The LAPPD subgroup formed around Wetstein (ISU) and Weinstein (ISU) with the goal of integrating large-area picosecond photodetectors into the Phase II detector upgrade. The first LAPPD acquired, serial #9, was purchased from Incom Inc. and transported to Iowa State for characterization, beginning the ANNIE LAPPD pedigree program.

**2018–2019 — LAPPD #25, #39, #40 acquisitions; ISU test stand work**
Additional LAPPDs were acquired: #25 for characterization work, and #39 and #40 as ANNIE deployment candidates. Early bench testing at ISU explored the DAQ chain for the analog readout systems developed by University of Chicago (the PSEC4 chip, ACDC boards, and ACC cards that form the backbone of the ANNIE LAPPD readout). Design work on the LVHV power distribution board (Low-Voltage High-Voltage board, designed by Bernhard Adams) began; this board would eventually handle all power distribution and slow control for each waterproof LAPPD module in ANNIE.

---

## 2020: ORC Preparation, Firmware Bring-Up, and Hardware Arrival

**October 1–9, 2020 — ACC/ACDC firmware bring-up and oscillator discovery**
The ANNIE LAPPD team (Julie Runnoe, Vincent Fischer at FNAL; David Greenshields at Warwick, UK) began the serious firmware integration effort needed to operate the ACDC readout cards in ANNIE's beam environment. David provided updated ACC and ACDC firmware via Dropbox, with the key October 2 release eliminating a known PSEC4 data readout bug that had produced duplicate samples at the end of each 64-word data block.

The first days of board testing at Lab 6 (Fermilab) revealed a fundamental hardware problem: the two ACC rev-B boards on hand had 25 MHz oscillators installed in place of the required 125 MHz oscillators. The clock mismatch prevented the ACDC boards from locking to the ACC-supplied clock (the central yellow "clock" LED on the ACDC remained dark). David diagnosed the issue remotely — checking the ACDC circuit, confirming the ACDC expects 40 MHz — and provided a temporary 25 MHz firmware compilation (ACC_25MHz.jic and ACDC_25MHz.jic) so the team could proceed with communication testing. Bernhard Adams ordered and soldered replacement 125 MHz oscillators over the weekend of October 7–9, and by October 9, Julie reported successful firmware installation with the corrected oscillators.

The firmware verification sequence that became standard: (1) flash ACC .jic via JTAG USB blaster, power cycle; (2) flash ACDC .jic; (3) confirm clock lock by checking central yellow ACDC LED; (4) run `./debug 0x00200000 r` to read an ACC data frame; (5) run LED on/off commands (`0x00400055` / `0x004000aa`) to verify ACC-to-ACDC command passing.

**October 2020 — LVHV enclosure arrives at FNAL; resin change**
The LVHV enclosure — the stainless steel housing for the LAPPD power distribution board — arrived at FNAL. The team received it enthusiastically ("it is beautiful"). Meanwhile, Vincent and Julie performed a Gd-doped water resin change procedure in SciBooNE Hall, maintaining the water quality for the ANNIE tank.

**October 2020 — ORC pre-walkthrough and documentation**
The team began preparing the Operational Readiness Committee (ORC) documentation required by FNAL to authorize LAPPD operation at Lab 6. This included an Overleaf-based technical document describing the dark box setup, dimensions, electrical connections, and safety features. Amanda Weinstein led the charge to get the ORC package ready for submission.

**November–December 2020 — Waterproof cable soak testing; ACDC LVDS issues**
Waterproof cable testing began at Lab 6, soaking the MacArtney/Falmat cables designed to route power, Ethernet, and alarm signals from the surface Breakout Box (BoB) to the underwater LAPPD housing. The 7 m Falmat cables with Amphenol dry-side connectors and MacArtney wet-side connectors were critical path items. Separately, power modification work on the ACDC boards revealed grounding and voltage problems with the FIN1104 LVDS chips originally installed. These chips would eventually be replaced by SY58605U LVDS buffers, but that failure mode would not fully surface until 2021.

---

## 2021: Integration, First Light, and First Underwater Operation

**January–March 2021 — RPi software installation; ACDC-RPi DAQ validation**
The ToolDAQ framework was ported to run on Raspberry Pi computers, which would serve as the LAPPD slow-control and DAQ interface nodes (the "ACC RPi" controlling the ACDC cards via USB, and a separate RPi for LVHV slow control). Early testing at Lab 6 achieved standalone data acquisition: 100 events recorded in ToolDAQ, then steadily increasing test statistics as the software matured. Marc Breisch (ISU) led standalone DAQ software development; Venkatesh Veeraraghavan (ISU) set up and validated both RPis.

**April 12, 2021 — "Successfully readout an ACDC card with two RPis in ToolDAQ!"**
Julie Runnoe posted this milestone to #lappd-sc. This was the first validation that the full two-RPi architecture — one for ACC/ACDC DAQ, one for LVHV slow control — worked within ToolDAQ. Simultaneously, the team had readout a full ACDC data frame via the two-computer system, a prerequisite for multi-board operation in the tank.

**April 16, 2021 — LAPPD #40 delivered to Lab 6**
Bernhard Adams delivered LAPPD assembly #40 to Lab 6 with the trigger board attached (HV wires, power wires, and digital communication lines dangling from the Ultem frame). An LVHV board previously used with LAPPD #31 was adapted for the ORC walkthrough, as the new LVHV designed for #40 was not yet complete (a missing linear regulator part was on order). The team agreed to use the LAPPD-31 LVHV as a temporary stand-in for the ORC demonstration, since the walkthrough didn't require powering the system.

**April 19, 2021 — ORC walkthrough for Lab 6 dark box passes**
Amanda Weinstein: "That went very well." The walkthrough covered the dark box setup with LAPPD #40 and the LVHV enclosure. The ORC committee evaluated safety of the HV system design, the dark-box light barriers, and the overall Lab 6 configuration. Remaining items: adding photos and schematic to the ORC document; confirming Zener diode voltage ratings. With ORC approval pending, the team could begin powered testing.

**April 2021 — Photocathode voltage limit review for LAPPD #40**
A critical design discussion established safe operating limits for LAPPD #40's photocathode-to-MCP gap voltage. The LAPPD had previously been operated at 150V across the PC gap, and a subsequent QE scan showed the QE had degraded — Amanda Weinstein concluded 150V was the culprit. Following discussion with Bernhard Adams (who noted that beyond 100V across the PC-MCP gap, timing resolution improvement becomes marginal anyway), the team established a hard operating limit of 75V across the PC gap for ANNIE deployment, with the LVHV resistive chain designed to produce 50V at normal operation. Zener diodes were added to the LVHV to enforce this limit.

**July–August 2021 — ACDC power modifications and HV system bring-up**
Bernhard Adams led modification work on the ACDC boards to accept power from the LVHV board (rather than benchtop supplies), enabling the fully integrated PAL (Packaged ANNIE LAPPD) architecture. A critical debugging campaign on LVHV #6 discovered a wrong DAC part: the LTC2631-LZ installed had Vref = 1.25 V instead of the correct part's Vref, causing incorrect voltage setpoints. The part was replaced.

**August 3, 2021 — LVHV delivers 2310 V to photocathode; HV system validated**
The LVHV board successfully delivered full high voltage (2310 V on the photocathode channel) to LAPPD #40 in the Lab 6 dark box. This was the first full end-to-end HV validation of the ANNIE PAL architecture.

**August 18, 2021 — First laser pulses from LAPPD #40**
"A laser pulse we saw today" — the first Cherenkov-proxy laser pulses were observed from LAPPD #40 on an oscilloscope in the Lab 6 dark box. The pulses were visible on the LAPPD anode strips via the ACDC analog front-end.

**August 23, 2021 — Self-trigger mode; dark pulses observed**
Self-trigger mode (firmware trigger mode 4) was validated with LAPPD #40. Dark pulses — likely single-MCP-photoelectrons from cosmic muons or dark noise — were observed at approximately 0.1–0.01 Hz. The low rate confirmed the dark box was sufficiently light-tight. ACDC debugging during this period was extensive: ACDC #6 had a shorted PSEC linear regulator; ACDC #25 stopped responding intermittently; ACDC #33 had firmware programmed but returned empty data frames. Each required individual diagnosis.

**August–September 2021 — Beam-gate firmware debugging and trigger mode 5**
Triggering in beam-gate coincidence mode (firmware trigger mode 5: self-trigger with beam-gate validation) proved elusive. Paul Hackspacher conducted systematic testing at Lab 6 and found that the beam-gate signal injected on SMA4 was not being detected by the ACC. David Greenshields provided remote debugging support, working through possibilities: wrong SMA port, incorrect beam-gate delay/length parameters, unconnected PPS input floating high. Key insight from David: the PPS input, if left unconnected, can float high and corrupt trigger logic — an unconnected SMA must be terminated with 50 Ω or the PPS divide ratio set to zero. David also confirmed a minimum beam-gate start delay of 100 ns was required (to allow the ACDC latency of ~4 clock cycles to be compensated). After flashing firmware v3.02 (ACC) with the corrected beam-gate handling, beam-gate triggering began working. Paul found that trigger mode 5 did trigger but only 35 of 400 events recorded signals — timestamps showed irregular intervals, suggesting the PSEC4 self-trigger signal jitter at 1 kHz input was exceeding the DAQ buffer rate (~4 ms per frame at 40 Mbps). Reducing the input rate to 100 Hz improved the fraction.

**August–September 2021 — SY58605U LVDS chip AC-coupling design**
Concurrent with the trigger debugging, Bernhard Adams and the LVHV team (Paul Stucky, UC Davis) were designing the LVHV board respin to fix the LVDS chip reliability problems. The original FIN1104 LVDS chips were replaced by SY58605U, but those chips had their own bug: under certain ground voltage conditions they fried. The fix was AC-coupling: 47 pF capacitors for the beam-gate signal line (which carries a non-DC-balanced signal) with a 100 Ω external terminator, and 100 nF capacitors for the communication/clock lines (which are DC-balanced and don't need external termination). Paul Stucky at UC Davis worked the schematic for the LVHV respin incorporating these fixes.

**September 2021 — Power outages and restart procedures**
Two Fermilab power outages (Labor Day weekend and again the following weekend) required coordinated shutdowns and restarts. The sequence: notify Marcus O'Flaherty to gracefully stop VME crates (PMT HV), notify Ben Richards for daq01 computers, power down lx02 and gw01/02, then physical hall access to verify. Networking issues post-outage (annie-daq01 routing through a MicroBooNE system that had gone offline) caused FTP copy failures until FNAL Networking resolved the routing change.

**November 10, 2021 — First successful data taking over waterproof cables**
A milestone message in #lappd-sc: 20,000 acquisitions successfully taken with the full chain — ACDC boards communicating over the MacArtney/Falmat waterproof cables to the surface Breakout Box. This validated the cable system end-to-end for the first time.

**November 2021 — SY58605U chip failures on ACC boards; root cause found**
Multiple ACC boards experienced LVDS failures — ports becoming unresponsive. The root cause was identified: SY58605U chips (the LVDS buffers) were being damaged by ground voltage drop under load. When the ACC board draws current, its ground reference lifted by ~270 mV relative to the ACDC ground, pushing the SY58605U input into an out-of-spec regime that fried the chips. Paul Rubinov at FNAL replaced the chips on affected ACC boards 13 and 2. The AC-coupling fix (47 pF for beam-gate, 100 nF for comms/clock) was confirmed as the production solution for the LVHV respin.

**December 17, 2021 — Beam-gate signal through waterproof cables**
"We've got beam gate going through the fully remediated cable!" — the beam-gate BNB spill signal was successfully routed end-to-end from the BNB trigger system through the waterproof cables to the ACDC board, with the AC-coupling modifications in place. This closed the last major hardware risk before underwater deployment.

**January 5, 2022 — ACDC LED light leak discovered; spurious triggers resolved**
During early 2022 shift operations, the team discovered that LEDs on ACDC #30 were not fully covered, causing light leakage into the dark box and producing spurious self-triggers. The LEDs were covered with black tape. This subtle source of trigger contamination had been masking clean dark-pulse measurements.

**January 14, 2022 — First transit time spread measurement**
The first formal transit time spread (TTS) measurement was made with LAPPD #40 in the Lab 6 dark box, using the laser system and the fully integrated ACDC readout. This was a key detector characterization step prior to water deployment.

**January 2022 — T0 alignment software validated**
Marc Breisch and the ToolDAQ team validated the T0 alignment algorithm using metadata bitmask: a 0x0007 mask applied to the PSEC4 coarse timestamp, multiplied by 32 ns, gave alignment to within 3.2 ns, with sub-100 ps refinement using the trigger edge timing. This software would be essential for reconstructing hit times in the ANNIE tank.

**January 2022 — Trigger board double-pulse investigation**
Shift logs and lappd-sc discussion documented a puzzling double-pulse pattern with ~200 ns separation appearing in LAPPD data. After investigation, the team concluded the double-pulse was likely an artifact of the trigger card logic (a ringing or reflection on the trigger signal path) rather than a genuine LAPPD signal — not a concern for physics analysis.

**February 7, 2022 — Overnight soak test; housing confirmed dry**
LAPPD #40 assembled into its waterproof housing was left overnight in a water bucket for a soak test at Lab 6. Morning inspection confirmed the housing interior was dry — the O-ring seal design was validated.

**February 21, 2022 — LAPPD #40 assembled into waterproof housing (final)**
Full assembly: LAPPD #40 installed in the stainless steel/acrylic waterproof housing with the LVHV board, two ACDC boards, the trigger board, and waterproof cables connected. The salt bridge — a conducting path between the LAPPD window and housing ground, providing the HV return path through water — was also installed.

**March 2, 2022 — First underwater LAPPD operation (world first)**
LAPPD #40 was immersed in a water bucket at Lab 6 and operated successfully while submerged. This was the first time any LAPPD had been operated underwater — a world first. All systems (HV, DAQ, slow control, waterproof cables) functioned nominally.

**March 29, 2022 — First deployment of LAPPD #40 in ANNIE tank**
LAPPD #40 was deployed in the ANNIE water tank at SciBooNE Hall, suspended in the central surfboard slot. The team managed access through the SciBooNE Hall two-person access system, coordinating with Carrie McGivern for hall access. This was the beginning of ANNIE Phase II LAPPD operations.

**April 1, 2022 — ORC formally approved for LAPPD in ANNIE tank**
Carrie McGivern announced in #lappd-sc: "I got an email stating that the ORC has been approved (it had been waiting on Steve's signature)." This authorized powered LAPPD operations inside the ANNIE tank.

**April 15, 2022 — "First neutrinos ever seen on an LAPPD"**
Matt Wetstein announced in #general that LAPPD #40 had recorded its first neutrino-induced events in the ANNIE tank — the first neutrino interactions ever detected by an LAPPD device anywhere in the world.

---

## 2022–2023: Multi-LAPPD Operations and Commissioning

**April–December 2022 — Slow-control reliability and HV readback debugging**
Early operations with LAPPD #40 in the tank revealed CAN bus readback reliability issues: the PIC microcontroller on the LVHV board occasionally returned truncated HV readback values (e.g., 350 V instead of 2350 V, or nonsensical multi-digit strings). The team (Ben Richards, Marc Breisch, Paul Hackspacher, Julie Runnoe) worked through the issue: increasing the inter-read delay to 10 seconds helped; the team also implemented multi-read averaging and outlier rejection in the monitoring software to prevent false emergency shutdowns. The root cause appeared to be CAN bus message corruption in the hall, possibly related to EMI or ground loops in the underwater cable system — the problem was more severe in-hall than at Lab 6 bench setups.

**April 2022 — LAPPD monitoring and shift infrastructure established**
Michael Nieslony (Mainz) expanded the LAPPD monitoring infrastructure: a live dashboard showing HV, temperature, thermistor plots, and system status (green/yellow/red). Temperature and humidity monitoring inside the housing was discussed. Marc Breisch developed the ToolDAQ LAPPD monitor service that ran continuously in the background and alerted shifters to anomalies.

**Summer–Fall 2022 — LAPPD #63 in dark box at Lab 6**
LAPPD #63 (a device with relatively low gain, as would be discovered) arrived at FNAL for characterization in the Lab 6 dark room before tank deployment. Rory Edwards and Rob Foster (Warwick, UK) led the Lab 6 testing campaign in January 2023, taking data with different voltages across the photocathode (up to 2500 V on the photocathode per Incom's maximum spec), varying laser optical filters, and mapping the LAPPD response across the face using the motorized translation stage. Matt Wetstein led analysis, working to understand the pulse-height distribution and determine whether a peaked (single-PE) response could be isolated.

**August 2023 — DocDB 4302: Gains at ROP (Run Operating Point)**
The team established the reference operating-point gains for all deployed LAPPDs, documented in DocDB 4302 and published in August 2023: LAPPD #40: 6.4×10⁶; LAPPD #63: 2.4×10⁶; LAPPD #64: 12.6×10⁶; LAPPD #39: 9.1×10⁶; LAPPD #58: 7.0×10⁶. These numbers reflected steady-state gains measured in the tank with the full waterproof cable and housing system.

---

## 2023–2024: LAPPD #63 Characterization and New Deployments

**January 2023 — LAPPD #63 Lab 6 testing campaign**
Rory Edwards and Rob Foster systematically characterized LAPPD #63 at Lab 6, taking data at multiple voltage settings and laser intensities. Data stored to `/pnfs/annie/persistent/LAPPDData/LAPPD63/`. Key finding: LAPPD #63 showed a relatively low gain (~2.4×10⁶ at ROP), requiring higher voltages to produce a peaked single-PE distribution. Matt noted the need for tight analysis-data iteration loops to converge on the optimal operating point.

**January 2023 — RPi power supply failure and recovery**
During early 2023 shifts, the ACC RPi lost power due to a faulty power supply (the surge protector trips and the RPi microUSB power connector was showing signs of under-voltage throttling, as reported by `vcgencmd get_throttled` returning `0x50005`). Andrew Sutton documented the diagnostic command. Marvin Ascencio Sosa and Andrew performed a hall access to swap the power connector; LAPPD events resumed on the anniedata.fnal.gov monitoring dashboard.

**January 2024 — LAPPD #40 retired and shipped to Incom**
LAPPD #40 was retired from the ANNIE tank after extended operation. The photocathode had undergone gain degradation due to ion-back-bombardment (a known aging mode in C5 glass high-alkali MCP substrates). The device was shipped back to Incom on December 13, 2023 (confirmed delivered December 18, 2023). Amanda Weinstein followed up with Incom to confirm receipt and schedule refurbishment.

**January 2024 — LAPPD #63 continued Lab 6 characterization**
Cathal Sweeney (ISU) took over Lab 6 dark-room operations for LAPPD #63. Work included covering motor controller LEDs (the lab had light leak issues), rewiring the THK/Maxon motorized translation stage, and acquiring laser data at 40 V across the PC gap. The team also discussed soak-testing logistics for new housing assemblies: screws and washers for the acrylic window/stainless-steel back-plate assembly were ordered from McMaster-Carr (M4×1.25" SS hex bolts, washers, and hex nuts), to be delivered to UC Davis for soak testing before tank deployment.

---

## 2024–2025: LAPPD #39, #58, #64 Deployments

**2024 — Multi-LAPPD surfboard configuration established**
The ANNIE surfboard was instrumented with three LAPPD slots: slot 1 (lower left) = LAPPD #39, slot 2 (center) = LAPPD #64, slot 3 (upper right) = LAPPD #58. Each LAPPD was operated with its own waterproof PAL assembly: waterproof housing, LVHV board, two ACDC cards, trigger board, and 7 m Falmat waterproof cable to the surface Breakout Box.

**ACDC assignments for three-LAPPD configuration:**
- LAPPD #39: ACDC cards 23 (top) and 30 (bottom)
- LAPPD #64: ACDC cards 24 (top) and 28 (bottom)
- LAPPD #58: ACDC cards 23 and 30 (reassigned from #40 after its retirement; note board renumbering after ACDC modifications)
- LAPPD #63 (dark room, not in tank): ACDC cards 33 (top) and 27 (bottom)

**June 2025 — LAPPD #64 MCP substrate confirmed: hybrid C5/C14**
A Slack discussion in June 2025 confirmed that LAPPD #64 has one MCP made from high-alkali C5 glass and one from low-alkali C14 glass — a unique hybrid configuration. This is significant for aging: C5 MCPs experience gain degradation under sustained illumination (ion-back-bombardment aging), while C14 MCPs do not. LAPPD #64's behavior in the ANNIE tank therefore depends on which MCP is upstream. LAPPD #58 (both MCPs from C14 glass) is not expected to age. LAPPD #39 (both MCPs from C5 glass) ages similarly to #40.

---

## 2025–2026: Physics Runs and System Maturation

**2025 — Sustained beam operations; neutron capture analysis**
With three LAPPDs operating in the ANNIE tank alongside 172 PMTs (20 bottom, 20 top, 122 barrel), the experiment entered sustained physics data-taking mode targeting neutron-capture coincidences from BNB neutrino interactions. The analysis pipeline in ToolAnalysis processed LAPPD hits alongside PMT hits and MRD muon tracks. The PSEC4 10.24 GSa/s, 97.7 ps/cell timing enabled sub-100 ps single-photon timing, fulfilling the ANNIE design specification.

**January 2026 — LAPPD #176 identified as next acquisition**
Team discussions in January 2026 Slack identified LAPPD #176 as the next device to acquire from Incom. Additionally, Joe Pastika (FNAL) offered LAPPD #43 as a potential replacement candidate for LAPPD #39, which was showing aging behavior consistent with its C5 glass MCPs. Planning for the ANNIE Run 4 configuration began.

**March 6, 2026 — Latest Slack record**
The latest Slack message in the downloaded export is dated March 6, 2026. By this date, three-LAPPD operations in ANNIE were ongoing, with the experiment producing publications on neutron detection efficiency and vertex reconstruction.

---

*Last updated: 2026-12-30. Sources: ANNIE Slack export (2016–March 2026), DocDB records, Feng 2026 ISU dissertation.*
