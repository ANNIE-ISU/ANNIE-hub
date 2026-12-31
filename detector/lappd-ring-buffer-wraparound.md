---
title: "LAPPD Ring-Buffer Wraparound and Stopping Point"
domain: detector
tags: [lappd, psec4, wraparound, trigger, timing, data-quality]
links_to:
  - detector/lappd-pedestals.md
  - detector/lappd-baseline.md
  - software/lappd-waveform-cleaning.md
  - software/annietree-lappd-waveforms.md
  - detector/lappd.md
last_updated: "2026-12-30"
sources:
  - "Angelico, Evan. Development of Large-Area MCP-PMT Photo-Detectors for a Precision Time-of-Flight System at the Fermilab Test Beam Facility. Univ. of Chicago PhD Dissertation, 2020. §5.1.2, §5.3.4, App. B."
  - "Slack lappd-sc, Dec 2020 (8-bin ordering and fixed offset)"
  - "Dec 2023 laser / no-laser waveform files; run 5154 entry 4544 (slides, 7 Oct 2026)"
  - "ANNIETree_5154.root (run 5154, Dec 2024)"
---

# LAPPD Ring-Buffer Wraparound and Stopping Point

**Domain:** Detector  
**Links to:** [LAPPD Pedestals](lappd-pedestals.md) · [LAPPD Baseline](lappd-baseline.md) · [Waveform Cleaning](../software/lappd-waveform-cleaning.md) · [ANNIETree Waveforms](../software/annietree-lappd-waveforms.md) · [LAPPD](lappd.md)  
**Last updated:** 2026-12-30

---

## Summary

"Wraparound" has been used for two different effects. The sharp discontinuity seen in all channels is almost certainly the **stopping point** (also called the hold point or trigger location), where the ring was halted. It is not the fixed step between cell 255 and cell 0, which is a smaller timing effect.

| | Stopping point | Cell 255 → 0 |
|---|---|---|
| Position | Set by when the trigger stops the ring | Always the same cell |
| Cause | The newest sample sits next to one about 25 ns older, and halting the ring corrupts nearby cells | Extra delay in the chip's sampling chain |
| Appearance | Sharp step and glitch across channels | Small kink where the signal is steep; little effect on a flat trace |
| Size | About 7–10 corrupted samples | A gap of about 530–605 ps instead of about 100 ps |
| Remedy | Put in time order, then exclude the end | Correct the sample times |

The sizes in the table are from Angelico 2020, measured on Rev B ACDC boards (one channel there gave 480 ps). ANNIE's deployed boards are also Rev B.

## How the Recording Stops

The chips do not start fresh for each event. They write around the ring continuously, one lap every 25 ns, in step with the board clock. When a trigger arrives, writing stops. Cells before the stopping point hold the current lap, and cells after it still hold the previous one.

```
            cell 0                               cell 255
Chip A:     |== this lap ==========|-- previous lap --|
                                   ^ stopped here
Chip B:     |== this lap ===============|- prev. lap -|
                                        ^ stopped here
```

The clock sets *when* each cell samples. The stop signal sets only *which cell is written last*. Chips that share a clock can therefore stop at different cells and still agree on time. What goes wrong is at the seam: a sample assigned to the wrong side is misplaced by a full 25 ns lap.

**Stopping point and starting line are different.** The *stopping point* is where recording ended. The *starting line* is where the cleaning code begins reading. The code places it 0.6–1.1 ns after the usual stopping point on the trigger channel, to stay clear of the seam. The samples between the two are really the oldest, but end up last in the time-ordered trace.

## Three Ways to Order the Samples

The same 256 samples can be listed in three different orders. These pages use the terms below; a bare "sample number" is ambiguous.

| Order | Position 0 is | Written as | Where it is found |
|---|---|---|---|
| **Cell order** (physical) | PSEC4 cell 0 | "cell 137" | New raw, uncorrected files |
| **Trigger-aligned order** | Chosen by software so that the trigger edge lands at the same number in every event | "aligned sample 137" | Older processed files, including `ANNIETree_5154.root` |
| **Time order** | The oldest sample in the recording | "8 ns before the trigger" | Computed from either of the others |

**Neither cell order nor trigger-aligned order is time order.** The memory is a ring, so the newest sample sits next to the oldest one, and that seam is the stopping point. In time, a recording starts at the *oldest* sample, on one side of the seam, runs around the ring (passing 255 → 0), and ends at the *newest* sample, on the other side. A higher number does not mean a later time.

Example, LAPPD 39 in run 5154, in **trigger-aligned** numbers:

| Order in time | Aligned samples | What is there |
|---|---|---|
| 1. Earliest | about 114–159 | Quiet: before the pulses and the trigger (the baseline window, 130–159, is here) |
| 2. | about 160–210 | Most of the earliest pulses |
| 3. | about 211–255, then 0–3 | Main wobble begins, then the trigger rises |
| 4. Latest | about 4–113 | Trigger high, wobble continues; the recording ends at the seam |

In **cell order**, the seam and everything in this table move around the ring from event to event. In a raw file, nothing except cell-fixed effects stays at a fixed number.

### Which order each correction needs

| Correction | Order needed | From a raw file | From a trigger-aligned file |
|---|---|---|---|
| Pedestals | Cell order | Use as it is | Undo the alignment first |
| Baseline | Any, once the quiet period is located | Locate the oldest samples in each event | Fixed numbers work |
| Trigger pickup | Lined up relative to the trigger | Align events first | Use as it is |
| Cell 255 → 0 timing gap | Cell order | Use as it is | Undo the alignment first |

## Finding the Stopping Point

The PSEC4 writes around its ring continuously until a trigger halts it. According to December 2020 Slack discussions, the trigger is clocked at 320 MHz, eight times the 40 MHz board clock, which divides the 256 cells into **8 bins of 32**. The rule given then for the stopping cell was:

> last 3 timestamp bits × 32, plus a fixed offset between 0 and 255

The fixed offset must be found experimentally. It depends on board layout and firmware, and recompiling the firmware can change it. Whether the current firmware still works this way needs to be confirmed; Angelico 2020 found that the equivalent counter in his firmware did not match the true position.

## Evidence in ANNIE Data

All sample numbers in this section are **trigger-aligned**, not cell numbers.

**Run 5154, entry 4544.** The trigger channel falls by about 290 mV in about one sample near sample 115, yet takes about 10 samples to rise near sample 0. The interpretation is that the fall is not a real edge but the stopping point, so true time runs 115 → 255 → 0 → 114. The strips are disturbed at about samples 100–113, just before it in time.

**Run 5154, all events.** These samples had already been shifted to line up the trigger edge, so the stopping point stays in nearly the same place:

- **LAPPD 39:** near sample 113, varying by a few samples.
- **LAPPD 58:** near sample 125. The trigger pulse usually ends first, so the drop is visible in only about 22% of trigger events. The [strips can be used instead](../software/lappd-waveform-cleaning.md#finding-the-stopping-point-from-the-strips).
- These positions are for the trigger channel. Strips stop at slightly different points; see below.
- The trigger rises at sample 3.8 (LAPPD 39) and 6.1 (LAPPD 58), and stays within about ±0.7 samples in 90% of events.
- Read in time order, from the oldest sample to the newest, most pulses come about 8 ns before the trigger they caused, as expected.
- Undoing the shift with the last 3 timestamp bits × 32, plus a further shift recovered from the data ([details](../software/annietree-lappd-waveforms.md#recovering-the-cell-sequence)), brings out a repeatable cell pattern on strips 1–14. This supports the 8-bin rule above, at least for one readout board.

### The stopping point differs from chip to chip

In run 5154, strips fall into blocks that stop together, within about one sample. Each block matches the channels of one six-channel PSEC4 chip. Usual stopping point, in samples (about 0.1 ns) relative to the drop on the same board's trigger channel:

| Board | Side 0 strips | Side 1 strips | LAPPD 39 | LAPPD 58 |
|---|---|---|---|---|
| 0 | 1–4 | – | −5 | −5 |
| 0 | 5–10 | – | −2 | −3 |
| 0 | 11–14 | 13–14 | −7 | −9 |
| 0 | – | 1–6 | +10 | +6 |
| 0 | – | 7–12 | −2 | −4 |
| 1 | 15–16 | 15–18 | −9 | −6 |
| 1 | 17–22 | – | −4 | −2 |
| 1 | 23–28 | – | +8 | +7 |
| 1 | – | 19–24 | −2 | −2 |
| 1 | – | 25–28 | −5 | −5 |

- **The chip pattern is fixed.** Each chip was found within one sample of its usual position in 87–97% of events on LAPPD 39 and 76–89% on LAPPD 58, where the jump is harder to measure.
- **The board's stopping point moves from event to event** by a few samples, and differently for the two boards. See [Tracking the offset between boards](../software/lappd-waveform-cleaning.md#tracking-the-offset-between-boards).
- **Pulse times do not follow the chip pattern.** The stopping point changes by up to 12 samples between neighbouring strips, with no matching step in the arrival of pulses shared by those strips. This supports the chips being in step. Fixed differences of about a sample are not ruled out.
- **Between boards this has not been shown.** It is not known whether cell 0 means the same moment on both.

The chip and board groupings are inferred from the data and should be checked against the ACDC channel map. A likely cause is that the stop signal reaches each chip at a different time, but this is not confirmed. In 2D displays, the pattern appears as a ragged edge at the end of the window.

**December 2023 laser and no-laser files** (200 events per board):

- The trigger channels step near sample 21, and the strips are disturbed at about samples 9–20.
- Samples 255 and 0 join smoothly, as expected if the real break is elsewhere.
- The glitch typically peaks at 2–5 mV, with a different shape in each channel.
- Its shape repeats between the two files with a correlation of 0.95–0.97.
- The event-to-event spread is also larger there, about 2.2 mV compared with 1.3–1.8 mV elsewhere.

These traces had already been processed and trigger-aligned, so the behaviour in cell order has not been checked.

## Recommended Treatment

1. **Subtract pedestals first**, in physical cell order. Reversing this order caused spurious structure in 2020.
2. **Find the stopping point** from the bin and fixed offset, and check it against the sharp step in the trigger channel.
3. **Put the trace in time order**, from the oldest sample to the newest. The corrupted samples are then at the end.
4. **Exclude about the 16 newest samples** (6% of the window), counted from each chip's own stopping point. Subtracting an average glitch may recover some of them, but they are noisier, and a pulse cut off there cannot be repaired.
5. **Treat 255 → 0 as a timing correction**, measured for each channel with sine-wave calibration data (Angelico 2020, App. B).

**Aligning raw files.** Raw files will be in cell order, which is what cell-fixed corrections need, but the [trigger pickup](lappd-trigger-pickup.md) needs events lined up relative to each other. This is an internal alignment and does not define absolute time. Two methods are available: the timestamp bits plus fixed offset, or the trigger channel's 100 mV rise, searched around the ring because it can cross 255 → 0. Using the bits and checking them against the edge would also measure the fixed offset for each board.

This has not yet been tested on raw ANNIE data.

## Do Signals Land on Random Cells?

Measuring [residual pedestals](lappd-pedestals.md) in busy data relies on pulses landing on different cells in each event. This should hold: photon arrival times are unrelated to the board's sampling clock, even if the ring can stop at only a few positions. The exceptions are noise from the board's own clock, the stopping-point glitch if only a few positions are possible, and software-triggered runs. Angelico 2020 notes that software triggering kept the corrupted samples at a fixed position.

To check, histogram pulse peaks and stopping points by physical cell number. The pulse-peak histogram should be flat.

## Open Questions

- What is the fixed offset for each board and firmware version in use?
- Is the trigger still clocked at 320 MHz?
- Why do the chips stop at different points, and does the inferred grouping match the ACDC channel map?
- Are the clocks of the two boards in step?
