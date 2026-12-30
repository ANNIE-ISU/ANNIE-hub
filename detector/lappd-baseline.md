---
title: "LAPPD Baseline Variation and Start-Up Ramp"
domain: detector
tags: [lappd, psec4, baseline, noise, data-quality, start-up]
links_to:
  - detector/lappd-pedestals.md
  - detector/lappd-ring-buffer-wraparound.md
  - detector/lappd-trigger-pickup.md
  - software/lappd-waveform-cleaning.md
last_updated: "2026-12-30"
sources:
  - "60k-event pedestal run (Slack lappd-sc, 31 Oct 2024)"
  - "Bench test with nothing attached (Slack lappd-sc, 11 Aug 2021)"
  - "Pedestal and baseline subtraction in LAPPD waveforms (slides, 7 Oct 2026)"
  - "ANNIETree_5154.root (run 5154, Dec 2024)"
---

# LAPPD Baseline Variation and Start-Up Ramp

**Domain:** Detector  
**Links to:** [LAPPD Pedestals](lappd-pedestals.md) · [Ring-Buffer Wraparound](lappd-ring-buffer-wraparound.md) · [Trigger Pickup](lappd-trigger-pickup.md) · [Waveform Cleaning](../software/lappd-waveform-cleaning.md)  
**Last updated:** 2026-12-30

---

*Sample numbers on this page are **trigger-aligned**, not physical cell numbers. See [Three Ways to Order the Samples](lappd-ring-buffer-wraparound.md#three-ways-to-order-the-samples).*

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

Entry 4544 also shows a wave of about 5 mV common to many channels at samples 0–100. The full run shows that this wave keeps a fixed time relative to the trigger in nearly all events. It is now described in [LAPPD Trigger Pickup](lappd-trigger-pickup.md).

### Event-to-event shifts in run 5154

| | LAPPD 39 | LAPPD 58 |
|---|---|---|
| Typical shift (68% half-width) | 0.5 mV | 0.8 mV |
| Range covering 98% of events | 6 mV | 11 mV |
| Drift of hourly medians over 22 hours | 0.04 mV | 0.08 mV |

- About 0.3 mV of the typical shift is measurement error.
- Baselines jump between events but barely drift, and one event's shift does not predict the next.
- Shifts are partly shared across all channels, on both sides.
- The largest go with big events: those with the most summed pulse height sit about 1 mV low, and sometimes 7–10 mV low.

## Estimating the Baseline

The current `LAPPDBaseline` tool averages samples 0–60 (110–160 for the trigger channel). This is vulnerable to pulses and waves in that range, including the wave described above.

**Updated recommendation:** use the **median of a quiet period early in the recording, before the pulses and the trigger arrive**. In run 5154 this is about 10–13 ns before the trigger rises, which is aligned samples 130–159 in that file. Those numbers are higher than the trigger's (about 4–6), but the samples are *earlier* in time, because the recording wraps around the ring. The median of the whole trace, recommended earlier, includes the [trigger pickup](lappd-trigger-pickup.md), which the simulation did not contain.

| Check of aligned samples 130–159 | LAPPD 39 | LAPPD 58 |
|---|---|---|
| Events with a listed pulse starting before aligned sample 160 | 3.4% | 2.1% |
| Channel traces with one | 0.12% | 0.09% |
| Agreement with the 85 samples that follow in time (no-trigger events) | 0.30 mV | 0.30 mV |

Pulses too small for the reconstruction to find are not counted. Thirty samples are enough: noise is 1.0–1.2 mV per sample. With 10 samples the agreement worsens to 0.45–0.6 mV. **In raw files, cells 130–159 have no special meaning.** The quiet period falls on different cells in each event. Find it by locating the oldest sample (the cell just past the stopping point, going around the ring) and counting forward in time, or by counting back from the trigger rise. Traces with a pulse in the quiet period should be flagged.

The simulation compared the median of the whole trace with the current tool. Numbers are in [Waveform Cleaning](../software/lappd-waveform-cleaning.md).

## Open Questions

- Do the discrete levels appear in current ANNIE data, and do whole chips move together?
- Why do large events pull the baseline down?
- Does the baseline follow temperature or trigger rate?
