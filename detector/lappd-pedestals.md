---
title: "LAPPD Pedestals (PSEC4 Cell Offsets)"
domain: detector
tags: [lappd, psec4, pedestal, calibration, data-quality]
links_to:
  - detector/lappd-baseline.md
  - detector/lappd-ring-buffer-wraparound.md
  - software/lappd-waveform-cleaning.md
  - detector/lappd-trigger-pickup.md
  - software/annietree-lappd-waveforms.md
  - detector/lappd.md
last_updated: "2026-12-30"
sources:
  - "Pedestal files: ACDC24/ACDC28 (Aug 2022), Pedestal4/Pedestal5 (Dec 2023)"
  - "Pedestal and baseline subtraction in LAPPD waveforms (slides, 7 Oct 2026)"
  - "Dec 2023 laser / no-laser waveform files (20231220_*_WaveForms_2D.root)"
  - "ANNIETree_5154.root (run 5154, Dec 2024)"
---

# LAPPD Pedestals (PSEC4 Cell Offsets)

**Domain:** Detector  
**Links to:** [LAPPD Baseline](lappd-baseline.md) · [Ring-Buffer Wraparound](lappd-ring-buffer-wraparound.md) · [Trigger Pickup](lappd-trigger-pickup.md) · [Waveform Cleaning](../software/lappd-waveform-cleaning.md) · [LAPPD](lappd.md)  
**Last updated:** 2026-12-30

---

## What a Pedestal Is

LAPPD waveforms are digitized by PSEC4 chips on the ACDC (Analog Charge to Digital Converter) boards. Each channel stores its signal on a ring of 256 capacitors, called **cells**, spaced by about 100 ps. Every cell has its own offset. The **pedestal** is the set of these offsets: one number per board, channel and cell, normally measured by averaging many empty events.

This page uses *pedestal* only for the pattern that is fixed to physical cells. The overall level of a trace, which can change from event to event, is the [baseline](lappd-baseline.md). The two overlap by a constant per channel, so any fit must fix that ambiguity. The convention used here is that each channel's residual pedestal pattern averages to zero over its 256 cells.

Pedestals only make sense in physical **cell order** (0–255). Raw files are already in that order. Older processed files are not; see [Three Ways to Order the Samples](lappd-ring-buffer-wraparound.md#three-ways-to-order-the-samples).

## What We Know

| Property | Value | Basis |
|---|---|---|
| Channel means | about 1600–2050 ADC counts | Oct 2026 slides |
| Cell-to-cell spread within a channel | 45–60 counts RMS (about 16.5 mV) | Oct 2026 slides, pedestal files |
| Conversion | 0.3 mV per count; pulses lower the raw count | ToolAnalysis (`LAPPDLoadStore`), slides |
| Correlation between neighbouring cells | about 0.01 (ACDC24) | Computed from the pedestal file |

Without pedestal subtraction, a 20 mV pulse is hidden by the pattern. Because neighbouring cells are unrelated while a pulse spans 10 or more samples, pedestals and pulses are easy to tell apart.

## Stability Between Runs Is Not Yet Established

Residuals were stable within run 5154 (see below). For longer periods, the group's experience is that pedestals are fairly stable, but the pedestal files checked so far cannot show it:

- The December 2023 files `Pedestal4.txt` and `Pedestal5.txt` are **byte-identical** to the August 2022 ACDC24 and ACDC28 files. They are copies, not new measurements.
- The 2025 set for runs 4966–5651 appears to reuse the ACDC24 map as well: its two anomalous channels (13 and 14) have the same means, 223 and 967 counts. This was read from the slides, not checked against the files.

**Before comparing two pedestal files, confirm that they are separate measurements.**

## Residual Pedestals

A residual pedestal is what remains when the calibration file no longer matches the detector. It can be measured in data that contain pulses: remove each event's baseline, then take the median over events for each cell. Pulses and external noise land on different cells in different events, so they mostly average out. See [Waveform Cleaning](../software/lappd-waveform-cleaning.md) for how well this works.

In the December 2023 files (200 events per board), a repeatable pattern of about 0.4–0.5 mV RMS was found. **Most of it is the glitch at the ring's stopping point, not a pedestal error** (see [Ring-Buffer Wraparound](lappd-ring-buffer-wraparound.md)). Outside that region the pattern is 0.2–0.4 mV RMS, part of which is statistical noise. Those files also appear to be trigger-aligned, which smears anything fixed to a cell, so they do not give a clean measurement of residual pedestals.

### Run 5154: residuals are small and stable

Residual patterns were measured on strips 1–14 of LAPPDs 39 and 58, after removing the baseline and [trigger pickup](lappd-trigger-pickup.md) and undoing the file's trigger alignment to recover the cell sequence:

| | LAPPD 39 | LAPPD 58 |
|---|---|---|
| Residual pattern (RMS) | 0.13 mV | 0.18 mV |
| Change between 3–4 hour blocks over 22 hours | None seen (sensitivity ~0.07 mV) | None seen (sensitivity ~0.12 mV) |

- Correcting for these patterns barely changes the waveforms.
- Baseline shifts do not bias the result if each trace's baseline is subtracted first: adding random 5 mV shifts changed the pattern by less than 0.0001 mV.
- Patterns learned from low- and high-baseline events differ by about 0.12 mV, more clearly in LAPPD 39. Very large events may be responsible, so consider leaving them out.
- This covers only what remains after the original pedestal subtraction, in one run. Strips 15–28 are untested because their cell order could not be recovered (see [LAPPD Waveforms in ANNIETree](../software/annietree-lappd-waveforms.md)).

## How to Measure Drift

1. Use raw ADC data, before pedestal subtraction and trigger alignment, so that cell numbers are known.
2. Exclude the samples near the stopping point, which falls on different cells in each event.
3. Make a residual map for each block of time, and compare the changes between blocks with the expected statistical error.
4. Check whether any changes follow chip, temperature or time since run start.

Splitting events *randomly* into two halves tests whether a pattern is real. It does not test for drift; for that, compare early events with late ones.

Noise locked to the board's own sampling clock hits the same cells every time and looks like a pedestal. If its size changes, it will look like pedestal drift.
