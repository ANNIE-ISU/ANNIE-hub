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

## Current Procedure (30 December 2026)

This has been tested on run 5154, LAPPDs 39 and 58. Everything is learned separately for each LAPPD, using half the events with a trigger pulse (channel 59 above 150 mV after baseline subtraction). It is tested on the other half.

**This version is written for run 5154, whose file is in trigger-aligned order.** Raw files start in cell order and need the changes listed under [Changes for raw files](#changes-for-raw-files).

**Prepare:** put each trace in time order, from the oldest sample to the newest. In this file that is the same rotation for every event, because the events are already aligned with each other.

**Learn:**

1. **Pickup shape:** subtract each trace's baseline, then take the median over events at each sample, separately for each channel.
2. **Residual pedestals** (strips 1–14 only): subtract the baseline, pickup shape and side median, limit what is left to ±6 mV, undo the trigger alignment to recover the cell sequence, and average over events for each cell.

**Apply, in this order:**

1. **Residual pedestals:** subtract the learned value for each cell.
2. **Spikes:** replace one-sample spikes with the mean of the neighbouring samples.
3. **Baseline:** subtract the median of a 30-sample quiet period near the start of the recording, before the pulses arrive.
4. **Pickup shape:** from 3 ns before the trigger, subtract each channel's shape at full size. Skip this for events with no trigger pulse.
5. **Side median:** over the same period, subtract the median of the strips on that side at each sample. Dead and edge strips are left out.

### Changes for raw files

The package follows these steps. They have been tested on simulated raw data and on real events rearranged into raw order, but not on a real raw file:

1. **Pedestals first,** directly in cell order. No realignment is needed.
2. **Find the stopping point in each event** from the timestamp bits plus the board's fixed offset, and check it against the trigger edge.
3. **Put the trace in time order.** The quiet period for the baseline is then near the start of every trace.
4. **Baseline and pickup** as above, with events lined up by the stopping point or trigger edge.

The alignment in steps 2–4 is temporary and internal. It does not define absolute time.

### Results

These are from the first version, before spike removal and with the pickup steps applied to the whole trace. The package gives the same noise during the pickup. Noise on side 1, strips 1–14, during the pickup, for events not used in learning (RMS after limiting values to ±15 mV):

| After this step | LAPPD 39 | LAPPD 58 |
|---|---|---|
| As stored | 5.07 mV | 5.26 mV |
| Baseline | 4.64 mV | 5.02 mV |
| Residual pedestals | 4.64 mV | 5.01 mV |
| Pickup shape | 2.23 mV | 3.27 mV |
| Side median | 1.68 mV | 2.97 mV |

In the current version, simulated 30 mV pulses added to real events keep 98–99% of their height during the pickup and all of it before the pickup.

### Known weaknesses

- **Side median and busy events.** When many strips have pulses, the quiet strips dip together and the median follows them, creating false bumps of up to about 4 mV. This now affects only pulses that arrive after the pickup starts.
- **More noise under the first pulses.** Starting the pickup steps 3 ns before the trigger leaves the first pulses untouched, but also leaves the noise shared across a side: 1.4 mV instead of 1.1 mV on LAPPD 39. This is one setting, `pickup_lead_ns`.
- **Hand-set values:** the quiet period and thresholds. The stopping point is now measured.

### Other artifacts

- **Dips on quiet strips.** In busy events, strips without pulses dip by roughly 5–10 mV at the same time as the pulses. This looks like crosstalk. It has been seen in example events but not measured systematically, and is not corrected.
- **One-sample spikes.** On LAPPD 58, rows 3, 19, 25 and 36 each have one in about 90% of events, moving between cells, which suggests a readout fault. On LAPPD 39, row 33 has one in about 9% of events, mostly in one cell. These are now patched; on LAPPD 58 row 25, the typical worst sample falls from about 350 mV to 6 mV.

## Simulator

The `LAPPDrawdata_analyzer` project contains a simulator (`lappd_sim.py`) that generates raw ADC waveforms with known pedestals, baselines, noise and pulses. Its README lists which settings come from data and which are guesses. By default it models data taken an hour after start-up; the ramp can be switched on.

**Known problems (29 December 2026):**

- The stopping-point glitch is one sample wide; in data it spans about 12.
- The simulated trigger pulse has a real falling edge. In data that edge appears to be the stopping point.
- The longer 255 → 0 gap is missing.
- The residual pedestal (0.45 mV) is too large. It was tuned to a pattern that was mostly the stopping-point glitch; run 5154 shows 0.13–0.18 mV.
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

1. Write the raw-file reader and test the package on real raw data.
2. Include both readout boards' timestamps in the raw files, so that pedestals on strips 15–28 can be tested.
3. Store the corrections as a layer in the final ROOT-tree format, matched by run and event number.
4. Add measured cell gains and cell widths.
5. Find out what varies from event to event in LAPPD 58, and measure the crosstalk.
6. Check whether the pickup shape and pedestals hold in other runs.
7. Correct the simulator problems listed above.
