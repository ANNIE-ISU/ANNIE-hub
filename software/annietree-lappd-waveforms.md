---
title: "LAPPD Waveforms in ANNIETree Files"
domain: software
tags: [lappd, data-format, root, annietree, waveforms]
links_to:
  - software/lappd-waveform-cleaning.md
  - software/toolanalysis.md
  - detector/lappd-ring-buffer-wraparound.md
  - detector/lappd-trigger-pickup.md
last_updated: "2026-12-30"
sources:
  - "ANNIETree_5154.root (run 5154, Dec 2024)"
---

# LAPPD Waveforms in ANNIETree Files

**Domain:** Software  
**Links to:** [Waveform Cleaning](lappd-waveform-cleaning.md) · [ToolAnalysis](toolanalysis.md) · [Ring-Buffer Wraparound](../detector/lappd-ring-buffer-wraparound.md) · [Trigger Pickup](../detector/lappd-trigger-pickup.md)  
**Last updated:** 2026-12-30

---

This layout was worked out from one file, `ANNIETree_5154.root`. **Files in the new raw, uncorrected format will differ**, especially in sample order and pedestal subtraction.

## Contents

The `Event` tree has 437,653 entries. Only 8,817 have LAPPD data (`HasLAPPD == 1`); the rest hold zeros. `LAPPDWaveform` expands to about 160 GB if read whole, so select entries first.

## Layout of `LAPPDWaveform`

Each entry is 180 rows × 256 samples: three blocks of 60 channels.

| Rows | LAPPD ID | Readouts in run 5154 |
|---|---|---|
| 0–59 | 64 | 32 |
| 60–119 | 58 | 3,206 |
| 120–179 | 39 | 6,014 |

Within each block of 60:

- **Row *r* and row *r* + 30 are the two ends of the same strip.** For LAPPDs 39 and 58, row numbers 1–28 match strip numbers 1–28. This was confirmed by comparing pulse shapes on the two rows.
- **Rows 30 and 59 carry the trigger signal.**
- Rows 0–29 are called side 0 and rows 30–59 side 1, matching `LAPPD_PulseSide` for most pulses checked.
- **`LAPPD_ChannelID` is not the row number.** Use `LAPPD_PulseStripNum` and `LAPPD_PulseSide` to match a pulse to a row.

## Processing Already Applied

- Pedestals are subtracted and values are in mV, with pulses positive.
- **Samples are in trigger-aligned order, not physical cell order.** Older code shifted each event so that the trigger rises near aligned sample 4 (LAPPD 39) or 6 (LAPPD 58). See [Three Ways to Order the Samples](../detector/lappd-ring-buffer-wraparound.md#three-ways-to-order-the-samples).
- Baselines are not removed.
- The two readout boards appear to have been shifted separately, each using its own trigger edge. The same aligned sample need not mean exactly the same moment on both.

Aligned sample 0 is **not** the start of the recording. For LAPPD 39 the oldest sample is near 114, and time runs 114 → 255, then 0 → 113. Aligned samples 130–159 are therefore *early*, 10–13 ns before the trigger, although their numbers are higher.

## Recovering the Cell Sequence

> cell = aligned sample + 32 × (last 3 bits of `LAPPD_Timestamp_Raw`) + extra shift + unknown constant (modulo 256)

**The extra shift is not recorded in the file.** In events with a trigger pulse it varies over about 32 samples from event to event. Events without one do not have it. Leaving it out smears the cell pattern. It can be recovered by matching each event's quiet samples to the [pedestal](../detector/lappd-pedestals.md) pattern across many channels, which gives a clear answer in about 99% of events.

This is needed only for trigger-aligned files; raw files already give the cell number. The formula brings out a repeatable cell pattern on **strips 1–14** and none on strips 15–28. The likely reason is that the two groups are read by different ACDC boards and the file keeps only one board's timestamp. This is an inference. Until it is resolved, residual pedestals on strips 15–28 are untested, not absent.
