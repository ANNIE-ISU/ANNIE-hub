---
title: "LAPPD Trigger Pickup (the Wobble)"
domain: detector
tags: [lappd, psec4, trigger, noise, pickup, data-quality]
links_to:
  - detector/lappd-baseline.md
  - detector/lappd-ring-buffer-wraparound.md
  - software/lappd-waveform-cleaning.md
  - software/annietree-lappd-waveforms.md
last_updated: "2026-12-30"
sources:
  - "ANNIETree_5154.root (run 5154, Dec 2024): 6,014 LAPPD 39 and 3,206 LAPPD 58 readouts"
---

# LAPPD Trigger Pickup (the Wobble)

**Domain:** Detector  
**Links to:** [LAPPD Baseline](lappd-baseline.md) · [Ring-Buffer Wraparound](lappd-ring-buffer-wraparound.md) · [Waveform Cleaning](../software/lappd-waveform-cleaning.md) · [LAPPD Waveforms in ANNIETree](../software/annietree-lappd-waveforms.md)  
**Last updated:** 2026-12-30

---

## Summary

Nearly all LAPPD strips carry a wave of several mV that keeps a fixed time relative to the trigger signal. In run 5154 it is the largest distortion found in the waveforms, far larger than residual [pedestals](lappd-pedestals.md). It repeats closely enough from event to event that most of it can be subtracted.

All numbers here are from run 5154, LAPPDs 39 and 58. Other runs have not been checked.

## Size

Typical (median) peak-to-peak size across the strips on each side:

| | Side 0 (rows 0–29) | Side 1 (rows 30–59) |
|---|---|---|
| LAPPD 39 | 7.4 mV | 15.2 mV |
| LAPPD 58 | 8.7 mV | 16.4 mV |

- It is about twice as large on side 1. Both recorded trigger channels (rows 30 and 59) are on that side. The trigger card is almost certainly on that side too, but this is still to be confirmed.
- It is largest on the middle strips (above 20 mV on side 1) and nearly absent on some edge strips.
- It reaches side 0 roughly 1–2 ns later than side 1, similar to the time a signal takes to cross the strips. It may be travelling along them.

## Timing

Times are relative to the trigger channel rising through 100 mV; negative means earlier. They do not depend on [how the samples are numbered](lappd-ring-buffer-wraparound.md#three-ways-to-order-the-samples).

| Time | What happens |
|---|---|
| −9.5 to −6.5 ns | Earliest pulse (median about −8 ns) |
| about −7 ns | Dip of about 1 mV that moves with the pulses, so probably caused by them |
| about −2.5 ns | Main wobble begins |
| 0 | Recorded trigger rises |
| 0 to at least +10 ns | Wobble swings positive, then negative |

The ~3 ns spread in the pulse-to-trigger delay is what a trigger clocked at 320 MHz would give.

### Timing across the strips

The pickup does not reach all strips at once. This is clearest in the first sharp dip:

- **LAPPD 39, side 1:** it starts about 2.8 ns before the trigger rise on the middle strips, and 1.7–2.0 ns before it near the edges.
- **LAPPD 58** is similar but less regular.
- The larger swings that follow are better aligned across strips.
- Strips 27–28 on side 1 of both LAPPDs, and strips 1 and 19 on side 1 of LAPPD 58, show almost no pickup.

An average over strips therefore blurs the shape and makes it slightly too small. The delays could come from the signal spreading from a point near the middle of side 1, or from different path lengths on the board. This has not been determined.

## Evidence That It Comes From the Trigger

- Its timing follows the trigger, not the pulses. The pulse time varies by about 3 ns, with no matching shift in the wobble (correlation 0.07 and −0.06).
- It is absent in the 5–7% of readouts with no trigger pulse. This is weaker evidence, because nearly all of those also have no pulses.

It begins before the *recorded* trigger edge, which suggests that the source is upstream of the recorded copy of the signal. The mechanism has not been identified.

## Removal

The two-step method is described in [Waveform Cleaning](../software/lappd-waveform-cleaning.md): subtract an average shape for each channel, then the median across the strips on each side. Typical spread on side 1 during the wobble, for events not used to build the shape:

| | Before | Average shape | + side median | No-trigger events |
|---|---|---|---|---|
| LAPPD 39 | 5.0 mV | 1.5 mV | 1.2 mV | 1.2 mV |
| LAPPD 58 | 5.5 mV | 2.6 mV | 2.2 mV | 0.9 mV |

- The average shape changed by less than 0.2 mV RMS between the two halves of the 22-hour run.
- Adjusting its size or timing for each event gained little.
- LAPPD 58 does not reach its normal noise level. Its changing trigger length explains very little of the excess.

## Effect on Physics

First pulses mostly arrive before the main wobble, so their timing should be only mildly affected. Later pulses sit on top of it. On side 1, 13% (LAPPD 39) and 24% (LAPPD 58) of the pulses in the file come after the trigger, where the wobble may be creating false ones. How many are false has not been measured.

## Open Questions

- Confirm that the trigger card is on side 1 (thought almost certain).
- What varies from event to event in LAPPD 58?
- Is the shape the same in other runs, or must it be learned for each one?
