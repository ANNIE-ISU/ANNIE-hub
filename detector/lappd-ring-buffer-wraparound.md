---
title: "LAPPD Ring-Buffer Wraparound and Stopping Point"
domain: detector
tags: [lappd, psec4, wraparound, trigger, timing, data-quality]
links_to:
  - detector/lappd-pedestals.md
  - detector/lappd-baseline.md
  - software/lappd-waveform-cleaning.md
  - detector/lappd.md
last_updated: "2026-12-29"
sources:
  - "Angelico, Evan. Development of Large-Area MCP-PMT Photo-Detectors for a Precision Time-of-Flight System at the Fermilab Test Beam Facility. Univ. of Chicago PhD Dissertation, 2020. §5.1.2, §5.3.4, App. B."
  - "Slack lappd-sc, Dec 2020 (8-bin ordering and fixed offset)"
  - "Dec 2023 laser / no-laser waveform files; run 5154 entry 4544 (slides, 7 Oct 2026)"
---

# LAPPD Ring-Buffer Wraparound and Stopping Point

**Domain:** Detector  
**Links to:** [LAPPD Pedestals](lappd-pedestals.md) · [LAPPD Baseline](lappd-baseline.md) · [Waveform Cleaning](../software/lappd-waveform-cleaning.md) · [LAPPD](lappd.md)  
**Last updated:** 2026-12-29

---

## Summary

"Wraparound" has been used for two different effects. The sharp discontinuity seen in all channels is almost certainly the **stopping point** (also called the hold point or trigger location), where the ring was halted. It is not the fixed step between cell 255 and cell 0, which is a smaller timing effect.

| | Stopping point | Cell 255 → 0 |
|---|---|---|
| Position | Set by when the trigger stops the ring | Always the same cell |
| Cause | The newest sample sits next to one about 25 ns older, and halting the ring corrupts nearby cells | Extra delay in the chip's sampling chain |
| Appearance | Sharp step and glitch across channels | Small kink where the signal is steep; little effect on a flat trace |
| Size | About 7–10 corrupted samples | A gap of about 530–605 ps instead of about 100 ps |
| Remedy | Reorder, then exclude | Correct the sample times |

The sizes in the table are from Angelico 2020, measured on Rev B ACDC boards (one channel there gave 480 ps).

## Finding the Stopping Point

The PSEC4 writes around its ring continuously until a trigger halts it. According to December 2020 Slack discussions, the trigger is clocked at 320 MHz, eight times the 40 MHz board clock, which divides the 256 samples into **8 bins of 32**. The rule given then was:

> last 3 timestamp bits × 32, plus a fixed offset between 0 and 255

The fixed offset must be found experimentally. It depends on board layout and firmware, and recompiling the firmware can change it. Whether the current firmware still works this way needs to be confirmed; Angelico 2020 found that the equivalent counter in his firmware did not match the true position.

## Evidence in ANNIE Data

**Run 5154, entry 4544.** The trigger channel falls by about 290 mV in about one sample near sample 115, yet takes about 10 samples to rise near sample 0. The interpretation is that the fall is not a real edge but the stopping point, so true time runs 115 → 255 → 0 → 114. The strips are disturbed at about samples 100–113, just before it.

**December 2023 laser and no-laser files** (200 events per board):

- The trigger channels step near sample 21, and the strips are disturbed at about samples 9–20.
- Samples 255 and 0 join smoothly, as expected if the real break is elsewhere.
- The glitch typically peaks at 2–5 mV, with a different shape in each channel.
- Its shape repeats between the two files with a correlation of 0.95–0.97.
- The event-to-event spread is also larger there, about 2.2 mV compared with 1.3–1.8 mV elsewhere.

These traces had already been processed and time-aligned, so the behaviour in raw cell numbers has not been checked.

## Recommended Treatment

1. **Subtract pedestals first**, in raw cell order. Reversing this order caused spurious structure in 2020.
2. **Find the stopping point** from the bin and fixed offset, and check it against the sharp step in the trigger channel.
3. **Reorder** the trace to start just after it, which puts the corrupted samples at the end.
4. **Exclude about the last 16 samples** (6% of the window). Subtracting an average glitch may recover some of them, but they are noisier, and a pulse cut off there cannot be repaired.
5. **Treat 255 → 0 as a timing correction**, measured for each channel with sine-wave calibration data (Angelico 2020, App. B).

This has not yet been tested on raw ANNIE data.

## Do Signals Land on Random Cells?

Measuring [residual pedestals](lappd-pedestals.md) in busy data relies on pulses landing on different cells in each event. This should hold: photon arrival times are unrelated to the board's sampling clock, even if the ring can stop at only a few positions. The exceptions are noise from the board's own clock, the stopping-point glitch if only a few positions are possible, and software-triggered runs. Angelico 2020 notes that software triggering kept the corrupted samples at a fixed position.

To check, histogram pulse peaks and stopping points by raw cell number. The pulse-peak histogram should be flat.

## Open Questions

- What is the fixed offset for each board and firmware version in use?
- Is the trigger still clocked at 320 MHz?
- Which ACDC revision is deployed? The [LAPPD](lappd.md) page lists Rev B, but the group's DAQ code is the `acdc-daq-revc` repository. This decides whether the 530–605 ps figure applies.
