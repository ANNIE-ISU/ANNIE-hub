# lappd-clean

Removes known distortions from LAPPD waveforms read out by PSEC4 chips: residual pedestals,
baseline shifts, trigger pickup, noise shared across a side, and one-sample spikes.

The raw data are never changed. The package works out the **corrections**, stores them in a
separate file, and rebuilds clean waveforms from the two with one formula ([FORMAT.md](FORMAT.md)).

The physics behind each correction is in the wiki:
[Waveform Cleaning](../../software/lappd-waveform-cleaning.md) ·
[Trigger Pickup](../../detector/lappd-trigger-pickup.md) ·
[Baseline](../../detector/lappd-baseline.md) ·
[Pedestals](../../detector/lappd-pedestals.md) ·
[Stopping Point and Sample Order](../../detector/lappd-ring-buffer-wraparound.md)

## Status

Version 0.1, tested on run 5154 (LAPPDs 39 and 58). **The new raw file format is not supported yet**:
its reader is a stub, waiting for a sample file. Everything after the reader has been tested on
simulated raw data, and on real events rearranged into raw order.

## Install

From this folder, with Python 3.9 or later (Anaconda works well):

    python -m pip install -e .
    python -m unittest discover tests

## Use

    lappd-clean learn   ANNIETree_5154.root --lappd 39 -o cal39.h5
    lappd-clean check   ANNIETree_5154.root --calibration cal39.h5
    lappd-clean correct ANNIETree_5154.root --calibration cal39.h5 -o corr39.h5
    lappd-clean export  ANNIETree_5154.root --corrections corr39.h5 -o clean39.h5

| Command | What it does |
|---|---|
| `learn` | Measures what repeats in every event of a run: pickup shape, residual pedestals, timing |
| `check` | Reports noise after each step and how well simulated pulses survive, using events not used by `learn` |
| `correct` | Works out the corrections for every event |
| `export` | Writes clean waveforms, for programs that cannot apply the formula themselves |

Learn a separate calibration for each LAPPD and each run. Whether one can be reused between runs has not been tested.

From Python:

```python
from lappd_clean import construct, corrections, readers

if __name__ == "__main__":      # needed because the reader uses several processes
    wf = readers.read_annietree("ANNIETree_5154.root", lappd_id=39)
    cal, cor = corrections.load("corr39.h5")
    clean = construct(wf.data, cal, cor)            # mV, [event, channel, time], oldest sample first
    ns = corrections.sample_times(cal, cor)         # relative to the trigger, not absolute time
    good = cor.flags == 0
```

On strips 15-28 of ANNIETree files the `no_pedestal` flag is always set, because the file has only one
board's timestamp. Test for the flags you care about instead of requiring zero in that case.

## What happens to each event

1. **Time order.** Find the oldest sample from the trigger bin (last 3 timestamp bits), or from the trigger edge if the bin is unknown.
2. **Pedestals.** Subtract each cell's pedestal and convert to mV.
3. **Spikes.** Replace one-sample spikes with the mean of their neighbours.
4. **Baseline.** Subtract the median of a quiet period early in the recording, before the pulses arrive.
5. **Pickup shape.** From 3 ns before the trigger, subtract each channel's average trigger pickup. Skipped if there is no trigger pulse.
6. **Side median.** Over the same period, subtract the median of the strips on each side.

## Modules

| Module | Job |
|---|---|
| `readers.py` | Files to the common `Waveforms` format |
| `waveforms.py` | The common format, channel map, and definitions of sample order |
| `steps.py` | One function for each effect; knows nothing about files |
| `pipeline.py` | `learn` and `correct`, which run the steps in order |
| `corrections.py` | The stored corrections, the formula, and saving and loading |
| `check.py` | Performance measurements |

### Adding a file format

Write one function in `readers.py` that returns a `Waveforms`, and add it to `READERS`.
`read_raw` shows what the raw format needs to provide: ADC counts in physical cell order, the last
3 timestamp bits of **both** boards, and a number identifying each event.

### Settings

All settings are in `Config` (`pipeline.py`) and are saved in the calibration file.

    cal = learn(wf, Config(pickup_lead_ns=None))

| Setting | Default | Meaning |
|---|---|---|
| `pickup_lead_ns` | 3.0 | When the pickup steps start, before the trigger. `None` covers the whole trace: less noise under the first pulses, but they lose 1-2% of their height |
| `baseline_window` | (5, 35) | Quiet period, in samples counted from the oldest |
| `spike_mv` | 25 | Smallest spike to patch; `None` turns patching off |
| `trigger_mv` | 150 | Pulse height that counts as a clear trigger |
| `common_min_fraction` | 0.3 | Strips with less than this share of the usual pickup are left out of the side median |
| `learn_every` | 2 | Learn from every 2nd usable event and keep the rest for checking |

## Performance on run 5154

Typical noise (68% half-width) on side 1 while the pickup is present, on events not used for learning:

| | Before | After | Events with no trigger |
|---|---|---|---|
| LAPPD 39 | 5.0 mV | 1.2 mV | 1.1 mV |
| LAPPD 58 | 5.4 mV | 2.2 mV | 0.9 mV |

Simulated 30 mV pulses keep 98-99% of their height during the pickup, and all of it before the pickup.

## Known limits

- LAPPD 58 does not reach its normal noise level. The cause is not known.
- Quiet strips dip by several mV when other strips have pulses. This is not corrected.
- If a board's trigger bin is unknown, the trigger edge places most events within one sample, but was well off in about 2% of LAPPD 39 events in a test. These are not flagged.
- Cell gains and cell widths are placeholders (one value for all cells) until calibrations exist.
- Pedestal errors that repeat every 32 cells cannot be told apart from signals fixed in time.
- A calibration from an ANNIETree file cannot be used on raw files.
- Events are matched to corrections by entry number, which breaks if files are merged or skimmed. The planned ROOT version should use run and event numbers.
- HDF5 storage is interim. The corrections are meant to become a layer in the final ROOT-tree format.
