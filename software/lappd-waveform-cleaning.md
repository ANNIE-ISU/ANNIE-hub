---
title: "LAPPD Waveform Cleaning: Method and Simulator"
domain: software
tags: [lappd, psec4, simulation, pedestal, baseline, noise, data-quality]
links_to:
  - detector/lappd-pedestals.md
  - detector/lappd-baseline.md
  - detector/lappd-ring-buffer-wraparound.md
  - detector/lappd-trigger-pickup.md
  - software/annietree-lappd-waveforms.md
  - projects/active.md
last_updated: "2026-12-30"
sources:
  - "LAPPDrawdata_analyzer project: lappd_sim.py, estimator_study.py (Dec 2026)"
  - "ANNIETree_5154.root (run 5154, Dec 2024)"
---

# LAPPD Waveform Cleaning: Method and Simulator

**Domain:** Software  
**Links to:** [LAPPD Pedestals](../detector/lappd-pedestals.md) · [LAPPD Baseline](../detector/lappd-baseline.md) · [Ring-Buffer Wraparound](../detector/lappd-ring-buffer-wraparound.md) · [Trigger Pickup](../detector/lappd-trigger-pickup.md) · [ANNIETree Waveforms](annietree-lappd-waveforms.md) · [Active Projects](../projects/active.md)  
**Last updated:** 2026-12-30

---

## Approach

The goal is to measure pedestal errors and baseline movement in data that also contain pulses and noise, since empty events cannot be taken in situ. Each raw sample is treated as a sum of parts that behave differently:

| Component | What identifies it |
|---|---|
| [Pedestal](../detector/lappd-pedestals.md) | Fixed to a physical cell; jagged from cell to cell |
| [Baseline](../detector/lappd-baseline.md) | One value per event and channel |
| Radio-frequency (RF) and sinusoidal noise | Smooth in time, shared by many channels, different phase in each event |
| [Trigger pickup](../detector/lappd-trigger-pickup.md) | Fixed relative to the trigger; similar shape in every event |
| Pulses | Localized (1–2 ns wide), seen at both ends of a strip |
| [Stopping-point glitch](../detector/lappd-ring-buffer-wraparound.md) | Fixed relative to where the ring stopped |

Pedestals must be studied in **physical cell order**. Trigger alignment rotates each event by a different amount and smears anything fixed to a cell. The terms used here for cell, trigger-aligned and time order are defined in [Three Ways to Order the Samples](../detector/lappd-ring-buffer-wraparound.md#three-ways-to-order-the-samples).

The working preference is to **start with medians and add complexity only where they fail**. A joint fit, or a neural network for pulse shapes, remains an option for busy events and RF noise. A general-purpose denoising network is a poor starting point because it can absorb pedestals and pulses together.

## Code

The procedure below is implemented in the Python package [`lappd-clean`](https://github.com/ANNIE-ISU/lappd-clean). It leaves the raw data unchanged and stores multiplicative, additive and timing corrections separately; one [formula](https://github.com/ANNIE-ISU/lappd-clean/blob/main/FORMAT.md) combines them into clean waveforms. The new raw file format needs one more reader, which is waiting for a sample file.

## Findings Not Yet in the Package

Further study of run 5154 (LAPPDs 39 and 58, late December 2026) changed several earlier conclusions. **The package still uses the older methods for everything in this table.**

| Finding | What it means for cleaning | Details |
|---|---|---|
| Processed files were shifted by an extra amount that is not recorded, different in each event | The earlier pedestal patterns were smeared out. With the shift recovered, residual pedestals are about five times larger and worth correcting | [Pedestals](../detector/lappd-pedestals.md#run-5154-residuals-are-larger-than-first-reported) |
| Each PSEC4 chip stops at its own point, up to 1.9 ns from the others | One starting line per board puts some samples at the wrong end of the trace | [Stopping point](../detector/lappd-ring-buffer-wraparound.md#the-stopping-point-differs-from-chip-to-chip) |
| The two boards' stopping points differ by an amount that changes in every event | It can be tracked. Alignment is deliberately not applied yet | [Tracking](#tracking-the-offset-between-boards) |
| Trigger pickup reaches different strips at different times | Shapes learned per channel handle this; the side median does not | [Pickup](../detector/lappd-trigger-pickup.md#timing-across-the-strips) |
| LAPPD 58 strips 18 and 19 each appear connected at one end only | Flag both; do not use their end-to-end time difference | [LAPPD 58](../detector/lappd-58.md#strips-18-and-19) |

Until the chip end points are included, treat roughly the last 2 ns and first 0.5 ns of each trace with caution.

### Finding the stopping point from the strips

The trigger channel shows a sharp drop at the stopping point only if its pulse is still high when recording ends. That is true in about 95% of LAPPD 39 trigger events, but only about 22% on LAPPD 58. The strips can be used instead:

1. At the stopping point, the newest sample sits next to the oldest. The newest still contains trigger pickup and the oldest is quiet, so each strip jumps by a few mV.
2. Learn each chip's fixed position relative to the trigger-channel drop, from events where the drop is visible.
3. In each event, for every possible stopping point, add up the size of the one-sample jumps over all usable strips on a board, allowing for each chip's position. The largest sum marks the stopping point.

Where the drop is visible, this agrees with it within one sample in 98% of events on LAPPD 39 and 92–95% on LAPPD 58, for each board. It needs trigger pickup, not pulses, so it does not work in events with no trigger pulse.

### Tracking the offset between boards

The offset is board 1's stopping point minus board 0's, in aligned samples. Strips 1–14 appear to be on board 0 and strips 15–28 on board 1.

| | LAPPD 39 | LAPPD 58 |
|---|---|---|
| Event-to-event spread (standard deviation) | 2.0 samples | 2.2 samples |
| Trigger events where both boards' stopping points are found consistently | 96% | 80% |
| Same, for the 10% of events with the weakest pickup | 67% | 54% |
| Same, for events with no trigger pulse | 0% | 0% |
| Offset agrees with the trigger-channel drops within one sample | 92% | 82% |

"Found consistently" means that two separate halves of the strips agree within one sample on each board.

- There is no sign of drift over the 22-hour run, and one event's offset does not predict the next. It must be measured in each event; do not fill gaps with an average.
- **Only the event-to-event change is meaningful.** The average depends on which chips are compared: with the trigger channels it is +2.3 (LAPPD 39) and −0.3 (LAPPD 58), but with the chips at strips 14 and 15 it is about 0 and +3.
- Large offsets are unsettled. On LAPPD 39, trigger drops give 10 samples or more in 38 of 5,283 events, but the strips find only 6. The strip search covers a limited range, and some drops may be misidentified.

**Does it affect timing?** Pulses shared between neighbouring strips should arrive at nearly the same time. The spread of their arrival differences, in samples:

| | LAPPD 39 | LAPPD 58 |
|---|---|---|
| Neighbours on the same board | 2.3 | 2.8 |
| Across the boards (strips 14 and 15) | 3.7 | 4.2 |
| Across, corrected by stopping point | 3.2 | 3.8 |
| Across, corrected by trigger edge | 3.6 | 4.1 |

The stopping point removes roughly a third of the extra variance; the improvement is less certain on LAPPD 58. The trigger edge makes no clear difference. The rest is unexplained. A constant delay between boards would not be seen by this method.

**Suggested record for each event:** both stopping points, their difference, and a status of *found*, *uncertain* (the halves disagree) or *not measurable* (no trigger pulse). Leave the offset blank for the last two.

## Current Procedure (30 December 2026)

This has been tested on run 5154, LAPPDs 39 and 58. Everything is learned separately for each LAPPD, using half the events with a trigger pulse (channel 59 above 150 mV after baseline subtraction). It is tested on the other half.

**This version is written for run 5154, whose file is in trigger-aligned order.** Raw files start in cell order and need the changes listed under [Changes for raw files](#changes-for-raw-files).

**Prepare:** put each trace in time order, from the oldest sample to the newest. In this file that is the same rotation for every event, because the events are already aligned with each other.

**Learn:**

1. **Pickup shape:** subtract each trace's baseline, then take the median over events at each sample, separately for each channel.
2. **Residual pedestals** (strips 1–14 only; this step needs replacing, see [below](#replacement-for-the-pedestal-step)): subtract the baseline, pickup shape and side median, limit what is left to ±6 mV, undo the trigger alignment to recover the cell sequence, and average over events for each cell.

**Apply, in this order:**

1. **Residual pedestals:** subtract the learned value for each cell.
2. **Spikes:** replace one-sample spikes with the mean of the neighbouring samples.
3. **Baseline:** subtract the median of a 30-sample quiet period near the start of the recording, before the pulses arrive.
4. **Pickup shape:** from 3 ns before the trigger, subtract each channel's shape at full size. Skip this for events with no trigger pulse.
5. **Side median:** over the same period, subtract the median of the strips on that side at each sample. Dead and edge strips are left out.

### Replacement for the pedestal step

Tested outside the package, for trigger-aligned files:

1. Find each event's shift by matching its quiet samples to the pedestal pattern, using many channels together.
2. For each channel and cell, take the **median over events**, using only the quiet period before the pulses and pickup.

Noise in the quiet period, for events not used in learning, falls from 0.98 to 0.75 mV (LAPPD 39) and from 1.37 to 0.79 mV (LAPPD 58). Every channel tested improves, and using the wrong cells makes it worse. Raw files will not need step 1.

### Changes for raw files

The package follows these steps. They have been tested on simulated raw data and on real events rearranged into raw order, but not on a real raw file:

1. **Pedestals first,** directly in cell order. No realignment is needed.
2. **Find the stopping point in each event** from the timestamp bits plus the fixed offset, and check it against the trigger edge. The offset should be set for each chip, not only each board.
3. **Put the trace in time order.** The quiet period for the baseline is then near the start of every trace.
4. **Baseline and pickup** as above, with events lined up by the stopping point or trigger edge.

The alignment in steps 2–4 is temporary and internal. It does not define absolute time.

### Results

These are from the first version, before spike removal and with the pickup steps applied to the whole trace. The package gives the same noise during the pickup. Noise on side 1, strips 1–14, during the pickup, for events not used in learning (RMS after limiting values to ±15 mV):

| After this step | LAPPD 39 | LAPPD 58 |
|---|---|---|
| As stored | 5.07 mV | 5.26 mV |
| Baseline | 4.64 mV | 5.02 mV |
| Residual pedestals (old method) | 4.64 mV | 5.01 mV |
| Pickup shape | 2.23 mV | 3.27 mV |
| Side median | 1.68 mV | 2.97 mV |

In the current version, simulated 30 mV pulses added to real events keep 98–99% of their height during the pickup and all of it before the pickup.

### Known weaknesses

- **Side median and busy events.** When many strips have pulses, the quiet strips dip together and the median follows them, creating false bumps of up to about 4 mV. This now affects only pulses that arrive after the pickup starts.
- **More noise under the first pulses.** Starting the pickup steps 3 ns before the trigger leaves the first pulses untouched, but also leaves the noise shared across a side: 1.4 mV instead of 1.1 mV on LAPPD 39. This is one setting, `pickup_lead_ns`.
- **Hand-set values:** the quiet period and thresholds. The stopping point is measured, but only once per board.
- **Side median and pickup timing.** It subtracts the same trace from every strip, although the pickup reaches strips at different times. It acts only on what is left after the pickup shape is removed.

### Other artifacts

- **Dips on quiet strips.** In busy events, strips without pulses dip by roughly 5–10 mV at the same time as the pulses. This looks like crosstalk. It has been seen in example events but not measured systematically, and is not corrected.
- **One-sample spikes.** On LAPPD 58, rows 3, 19, 25 and 36 each have one bad cell, with a nearly constant offset of about +31, −33, +352 and −77 mV in at least 97% of trigger events. It is the same physical cell in at least 99.9% of the events that could be checked. **An earlier version of this page said the spikes moved between cells; that was wrong**, because the file's extra shift had not been removed. A wrong value in the pedestal file is a likely cause, so a fixed correction or a mask should work. On LAPPD 39, row 33 has a spike in about 3% of trigger events, 94% of them in one cell. That one comes and goes, so it needs a mask or an event-by-event check. The physical cell numbers need raw data, because the file's order has an unknown constant. The package currently patches spikes with the mean of the neighbouring samples.

## Simulator

The `LAPPDrawdata_analyzer` project contains a simulator (`lappd_sim.py`) that generates raw ADC waveforms with known pedestals, baselines, noise and pulses. Its README lists which settings come from data and which are guesses. By default it models data taken an hour after start-up; the ramp can be switched on.

**Known problems (29 December 2026):**

- The stopping-point glitch is one sample wide; in data it spans about 12.
- The simulated trigger pulse has a real falling edge. In data that edge appears to be the stopping point.
- The longer 255 → 0 gap is missing.
- The residual pedestal (0.45 mV) was tuned to a pattern that was mostly the stopping-point glitch. Run 5154 now gives 0.62 mV (LAPPD 39) and 1.03 mV (LAPPD 58).
- All chips stop together; in data they do not.
- Trigger pickup, the largest effect in real data, is missing, as are crosstalk and one-sample spikes.

## Estimator Results (Simulation Only)

These come from 600 simulated events per case, with 5–10 mV RF bursts present in about half of events. They compare methods and are not predictions for real data. In particular, the simulation has no trigger pickup, so its result for the median of the whole trace does not carry over (see [LAPPD Baseline](../detector/lappd-baseline.md)).

**Baseline error**, RMS over events and strips, with the fraction of traces wrong by more than 2 mV:

| Method | 10 photons per event | 30 photons per event |
|---|---|---|
| Mean of samples 0–60 (current tool) | 1.86 mV (12%) | 3.10 mV (27%) |
| Median of the trace | 0.47 mV (0.7%) | 0.90 mV (5.7%) |
| Mask pulses and remove shared wave | 0.33 mV (0.5%) | 0.84 mV (4.6%) |

**Residual pedestal error**, RMS, for a true pattern of 0.47 mV:

| Method | 10 photons per event | 30 photons per event |
|---|---|---|
| Median over events | 0.107 mV | 0.125 mV |
| Two passes: mask pulses, remove wave, average | 0.087 mV | 0.100 mV |
| Best possible (pulses and noise known exactly) | 0.065 mV | 0.067 mV |

With 1800 events, the median's pedestal error at 10 photons per event falls to 0.065 mV.

As a rough estimate, a 0.5 mV baseline error on a 20 mV pulse changes the pulse height by 2–3%, the charge by about 4%, and the time by about 25 ps for a fixed threshold or 15 ps for a 50% constant fraction. The effects double for a 10 mV pulse.

## Next Steps

1. Update the package: the new pedestal step, an end point for each chip, the offset record, and flags for LAPPD 58 strips 18 and 19.
2. Write the raw-file reader and test the package on real raw data.
3. Include both readout boards' timestamps in the raw files, so that pedestals on strips 15–28 can be tested.
4. Store the corrections as a layer in the final ROOT-tree format, matched by run and event number.
5. Add measured cell gains and cell widths.
6. Find out what varies from event to event in LAPPD 58, and measure the crosstalk.
7. Check whether the pickup shape and pedestals hold in other runs.
8. Correct the simulator problems listed above.
