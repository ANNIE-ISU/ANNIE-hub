# LAPPD corrections format, version 1

The raw data are never changed. A corrections file holds everything needed to turn
them into clean waveforms with one formula. One HDF5 file covers one LAPPD and one run.

## The formula

For event `e`, channel `c` and time position `t` (0 = oldest sample, 255 = newest):

```
i = (start[e,b] + t) mod 256              sample number in the input file
k = (i + cell_offset[e,b]) mod 256        PSEC4 cell

clean[e,c,t] = scale[c,k] * ( data[e,c,i] - pedestal[c,k] )
             - baseline[e,c]
             - pickup_scale[e]  * pickup[c,t]
             - common_weight[c] * common[e,s,t]
             + patch[e,c,t]
```

`b` is the channel's readout board and `s` its side. Results are in mV, pulses positive.
If `cell_offset` is -1 the cell is unknown: use the channel's mean `pedestal` and `scale`.
`construct()` in `corrections.py` is the reference version.

## `/calibration`: the same for every event

| Name | Shape | Kind | Meaning |
|---|---|---|---|
| `scale` | channel, cell | multiply | mV per input unit; negative for raw counts |
| `pedestal` | channel, cell | add | in input units |
| `pickup` | channel, time | add | average trigger-pickup shape, mV |
| `common_weight` | channel | multiply | share of the side's common signal; 0 for dead or edge strips |
| `start_offset` | board | timing | oldest sample when the trigger bin is 0 |
| `trigger_position` | attribute | timing | usual time position of the trigger rise |
| `cell_width_ns` | channel, cell | timing | time from each cell to the next |
| `learned_from` | event | - | events used for learning; leave these out when testing |
| `channels/` | channel | - | strip, side and board of each row; trigger row of each board |

Attributes: `lappd_id`, `order` (sample order of the input), `source`, `config` (settings, JSON).

## `/events`: one entry per event

| Name | Shape | Kind | Meaning |
|---|---|---|---|
| `event_id` | event | - | entry number in the source file |
| `start` | event, board | timing | input sample number of the oldest sample |
| `cell_offset` | event, board | timing | converts input sample to cell; 0 for raw files, -1 if unknown |
| `baseline` | event, channel | add | mV |
| `pickup_scale` | event | multiply | 1, or 0 when there is no clear trigger pulse |
| `common` | event, side, time | add | median across the strips of a side, mV |
| `trigger_time` | event | timing | time position of the trigger rise, or nan |
| `flags` | event, channel | - | bits below |
| `patch_index`, `patch_value` | patch | add | (event row, channel, time) and mV; replaces one-sample spikes |

| Flag | Bit | Meaning |
|---|---|---|
| `no_trigger` | 1 | no trigger pulse, so the pickup shape was not subtracted |
| `weak_trigger` | 2 | trigger pulse of doubtful size; pickup shape not subtracted |
| `edge_mismatch` | 4 | trigger edge more than 3 samples from where the trigger bin puts it |
| `not_aligned` | 8 | no trigger bin and no trigger edge, so time order is wrong |
| `pulse_in_baseline` | 16 | pulse-like signal in the quiet period; do not trust the baseline |
| `spike` | 32 | at least one sample was patched |
| `no_pedestal` | 64 | cell unknown; residual pedestal not applied |

## Notes

- Times are for lining events up with each other. They are not absolute times.
- `scale` and `cell_width_ns` are placeholders for now: one value for every cell. They are
  in the format so that gain and sine-wave timing calibrations can be added later.
- For trigger-aligned (ANNIETree) input, cell numbers are right relative to each other but
  carry an unknown constant offset. A calibration from such a file cannot be used on raw files.
