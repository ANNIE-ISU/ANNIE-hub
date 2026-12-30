---
title: "LAPPD Waveform Cleaning: Method and Simulator"
domain: software
tags: [lappd, psec4, simulation, pedestal, baseline, noise, data-quality]
links_to:
  - detector/lappd-pedestals.md
  - detector/lappd-baseline.md
  - detector/lappd-ring-buffer-wraparound.md
  - projects/active.md
last_updated: "2026-12-29"
sources:
  - "LAPPDrawdata_analyzer project: lappd_sim.py, estimator_study.py (Dec 2026)"
---

# LAPPD Waveform Cleaning: Method and Simulator

**Domain:** Software  
**Links to:** [LAPPD Pedestals](../detector/lappd-pedestals.md) · [LAPPD Baseline](../detector/lappd-baseline.md) · [Ring-Buffer Wraparound](../detector/lappd-ring-buffer-wraparound.md) · [Active Projects](../projects/active.md)  
**Last updated:** 2026-12-29

---

## Approach

The goal is to measure pedestal errors and baseline movement in data that also contain pulses and noise, since empty events cannot be taken in situ. Each raw sample is treated as a sum of parts that behave differently:

| Component | What identifies it |
|---|---|
| [Pedestal](../detector/lappd-pedestals.md) | Fixed to a physical cell; jagged from cell to cell |
| [Baseline](../detector/lappd-baseline.md) | One value per event and channel |
| Radio-frequency (RF) and sinusoidal noise | Smooth in time, shared by many channels, different phase in each event |
| Pulses | Localized (1–2 ns wide), seen at both ends of a strip |
| [Stopping-point glitch](../detector/lappd-ring-buffer-wraparound.md) | Fixed relative to where the ring stopped |

Pedestals must be studied in **raw cell order**. Time alignment rotates each event by a different amount and smears anything fixed to a cell.

The working preference is to **start with medians and add complexity only where they fail**. A joint fit, or a neural network for pulse shapes, remains an option for busy events and RF noise. A general-purpose denoising network is a poor starting point because it can absorb pedestals and pulses together.

## Simulator

The `LAPPDrawdata_analyzer` project contains a simulator (`lappd_sim.py`) that generates raw ADC waveforms with known pedestals, baselines, noise and pulses. Its README lists which settings come from data and which are guesses. By default it models data taken an hour after start-up; the ramp can be switched on.

**Known problems (29 December 2026):**

- The stopping-point glitch is one sample wide; in data it spans about 12.
- The simulated trigger pulse has a real falling edge. In data that edge appears to be the stopping point.
- The longer 255 → 0 gap is missing.
- The residual pedestal (0.45 mV) is probably too large, because it was tuned to a pattern that was mostly the stopping-point glitch.

## Estimator Results (Simulation Only)

These come from 600 simulated events per case, with 5–10 mV RF bursts present in about half of events. They compare methods and are not predictions for real data.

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

1. Obtain raw ADC data, before pedestal subtraction and alignment, with timestamps and trigger-bin information. Run 5154 and the October 2024 pedestal run are good candidates.
2. Locate the stopping point and test the reorder-and-exclude steps.
3. Histogram pulse peaks and stopping points by cell number.
4. Compare residual pedestals from early and late parts of a run.
5. Compare the median baseline with the current tool, trace by trace.
6. Correct the simulator problems listed above.
