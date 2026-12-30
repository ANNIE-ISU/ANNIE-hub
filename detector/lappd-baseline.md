---
title: "LAPPD Baseline Variation and Start-Up Ramp"
domain: detector
tags: [lappd, psec4, baseline, noise, data-quality, start-up]
links_to:
  - detector/lappd-pedestals.md
  - detector/lappd-ring-buffer-wraparound.md
  - software/lappd-waveform-cleaning.md
last_updated: "2026-12-29"
sources:
  - "60k-event pedestal run (Slack lappd-sc, 31 Oct 2024)"
  - "Bench test with nothing attached (Slack lappd-sc, 11 Aug 2021)"
  - "Pedestal and baseline subtraction in LAPPD waveforms (slides, 7 Oct 2026)"
---

# LAPPD Baseline Variation and Start-Up Ramp

**Domain:** Detector  
**Links to:** [LAPPD Pedestals](lappd-pedestals.md) · [Ring-Buffer Wraparound](lappd-ring-buffer-wraparound.md) · [Waveform Cleaning](../software/lappd-waveform-cleaning.md)  
**Last updated:** 2026-12-29

---

## What the Baseline Is

The baseline is the overall level of a channel's trace in one event: where it sits when no pulse is present. Unlike the [pedestal](lappd-pedestals.md), which is a fixed pattern over the 256 cells, the baseline is a single value per event and channel, and it moves.

## Observed Behaviour

### Start-up ramp

A 60,000-event pedestal run, reported on 31 October 2024, followed one channel and one sample over time. *(Attribution to confirm: probably Marvin's study.)*

- The reading started roughly **500 ADC counts (150 mV) low** and rose to its working level, mostly within the first ~15 seconds.
- In the first run it then fell by about 60 counts (18 mV) over roughly 40 minutes.
- The ramp appeared again when a second run was started. The slow fall afterwards was much smaller.

Normal analysis should use data taken well after start-up. The ramp still matters for short runs, for the first events of each run, and for any pedestal file made from data that include it.

### Discrete levels

In an August 2021 bench test with nothing connected to the ACDC, one channel showed **three distinct levels**, roughly 6–10 mV apart, with individual events falling on one or another. It is not known whether a whole chip changes level together, how often this happens in ANNIE, or what causes it.

### Channel and chip offsets

After pedestal subtraction, groups of channels sit at different levels. In run 5154, entry 4544 (LAPPD 39), the offsets are several mV between groups and up to about 20 mV from zero.

### Waves shared by many channels

Entry 4544 also shows a wave of about 5 mV common to many channels at samples 0–100. It begins at about the same place as the trigger signal, so it may be pickup from that signal rather than external radio-frequency (RF) noise. This is a hypothesis.

## Estimating the Baseline

The current `LAPPDBaseline` tool averages samples 0–60 (110–160 for the trigger channel). This is vulnerable to pulses and waves in that range, including the wave described above.

The recommended default is the **median of the trace**, leaving out the samples near the [stopping point](lappd-ring-buffer-wraparound.md). It is simple, has nothing to tune, and performed much better in simulation. It is less reliable in very busy events, and it does not remove RF waves; it only finds the level beneath them. Numbers are in [Waveform Cleaning](../software/lappd-waveform-cleaning.md).

## Open Questions

- Do the discrete levels appear in current ANNIE data, and do whole chips move together?
- How large is the event-to-event baseline spread long after start-up?
- Does the baseline follow temperature, trigger rate or time since the last event?
