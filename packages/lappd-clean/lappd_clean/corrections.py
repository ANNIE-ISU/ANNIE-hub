"""The stored corrections, and the one formula that applies them. FORMAT.md describes both.

`construct` is deliberately plain numpy, so that it is easy to port to C++."""
from dataclasses import dataclass, fields
import numpy as np
from .waveforms import ChannelMap, N, UNKNOWN

FORMAT_VERSION = 1

# Bits of Corrections.flags [event, channel]
FLAGS = {
    "no_trigger": 1,            # no trigger pulse: pickup shape not subtracted
    "weak_trigger": 2,          # trigger pulse of doubtful size: pickup shape not subtracted
    "edge_mismatch": 4,         # trigger edge disagrees with the trigger bin
    "not_aligned": 8,           # no way to find the oldest sample: time order is wrong
    "pulse_in_baseline": 16,    # something pulse-like in the quiet period
    "spike": 32,                # one or more samples were patched
    "no_pedestal": 64,          # cell order unknown: residual pedestal not applied
}


@dataclass
class Calibration:
    """Corrections that are the same for every event in a run. One per LAPPD."""
    lappd_id: int
    channels: ChannelMap
    scale: np.ndarray           # [channel, cell]  multiplicative, mV per input unit (signed)
    pedestal: np.ndarray        # [channel, cell]  additive, input units
    pickup: np.ndarray          # [channel, time]  additive, mV
    common_weight: np.ndarray   # [channel]        multiplies the event's shared signal
    start_offset: np.ndarray    # [board] oldest sample for trigger bin 0
    trigger_position: float     # usual time position of the trigger rise (samples)
    cell_width_ns: np.ndarray   # [channel, cell]  time from each cell to the next
    learned_from: np.ndarray    # event_id of the events used
    order: str                  # sample order of the files this calibration applies to
    source: str = ""
    config: str = ""


@dataclass
class Corrections:
    """Corrections that change from event to event."""
    event_id: np.ndarray        # [event]
    start: np.ndarray           # [event, board] input sample number of the oldest sample
    cell_offset: np.ndarray     # [event, board] cell = (input sample + offset) % 256; -1 unknown
    baseline: np.ndarray        # [event, channel] mV
    pickup_scale: np.ndarray    # [event] multiplies the pickup shape; 0 = no trigger
    common: np.ndarray          # [event, side, time] mV
    trigger_time: np.ndarray    # [event] time position of the trigger rise; nan if none
    flags: np.ndarray           # [event, channel]
    patch_index: np.ndarray     # [patch, 3] (event row, channel, time position)
    patch_value: np.ndarray     # [patch] mV added to that sample

    def __len__(self):
        return len(self.event_id)

    def select(self, first, last):
        """Events first..last-1."""
        keep = (self.patch_index[:, 0] >= first) & (self.patch_index[:, 0] < last)
        kw = {f.name: getattr(self, f.name)[first:last] for f in fields(self) if not f.name.startswith("patch")}
        return Corrections(**kw, patch_index=self.patch_index[keep] - [first, 0, 0], patch_value=self.patch_value[keep])

    @classmethod
    def join(cls, parts):
        out, first = {}, 0
        shifted = []
        for p in parts:
            shifted.append(p.patch_index + [first, 0, 0])
            first += len(p)
        for f in fields(cls):
            out[f.name] = np.concatenate(shifted if f.name == "patch_index" else [getattr(p, f.name) for p in parts])
        return cls(**out)


def indices(start, cell_offset, channels):
    """Input sample number and cell for every [event, channel, time]. Cell is -1 if unknown."""
    sample = (start[:, channels.board, None] + np.arange(N)) % N
    offset = cell_offset[:, channels.board, None]
    return sample, np.where(offset == UNKNOWN, -1, (sample + offset) % N)


def to_mv(data, sample, cell, cal):
    """Steps 1 and 2 of the formula: time order, then pedestal and scale."""
    d = np.take_along_axis(data, sample, 2).astype(np.float32)
    ch = np.arange(d.shape[1])[None, :, None]
    known = cell >= 0
    pedestal = np.where(known, cal.pedestal[ch, cell], cal.pedestal.mean(1)[None, :, None])
    scale = np.where(known, cal.scale[ch, cell], cal.scale.mean(1)[None, :, None])
    return ((d - pedestal) * scale).astype(np.float32)


def construct(data, cal, cor):
    """Clean waveforms [event, channel, time] in mV, oldest sample first.

    clean = scale[c,k] * (data[e,c,i] - pedestal[c,k]) - baseline[e,c]
            - pickup_scale[e] * pickup[c,t] - common_weight[c] * common[e,side(c),t] + patch
    with  i = (start[e,b] + t) % 256   and   k = (i + cell_offset[e,b]) % 256
    """
    if len(data) != len(cor):
        raise ValueError(f"{len(data)} waveforms but {len(cor)} sets of corrections")
    sample, cell = indices(cor.start, cor.cell_offset, cal.channels)
    v = to_mv(data, sample, cell, cal)
    v -= cor.baseline[:, :, None]
    v -= cor.pickup_scale[:, None, None] * cal.pickup
    v -= cal.common_weight[None, :, None] * cor.common[:, cal.channels.side]
    e, c, t = cor.patch_index.T
    v[e, c, t] += cor.patch_value
    return v


def sample_times(cal, cor):
    """Time of every sample [event, channel, time] in ns, relative to the trigger rise.

    This is for comparing events with each other; it is not absolute time.
    Unequal cell widths are used only where the cell is known."""
    _, cell = indices(cor.start, cor.cell_offset, cal.channels)
    ch = np.arange(len(cal.channels.strip))[None, :, None]
    width = np.where(cell >= 0, cal.cell_width_ns[ch, cell], cal.cell_width_ns.mean(1)[None, :, None])
    t = np.cumsum(width, 2) - width
    trig = np.where(np.isfinite(cor.trigger_time), cor.trigger_time, cal.trigger_position)
    whole = np.clip(trig.astype(int), 0, N - 1)[:, None, None]
    zero = np.take_along_axis(t, np.broadcast_to(whole, t.shape[:2] + (1,)), 2)
    return t - zero - ((trig - trig.astype(int))[:, None, None] * cal.cell_width_ns.mean())


# --- storage -----------------------------------------------------------------

def _write(group, obj):
    for f in fields(obj):
        v = getattr(obj, f.name)
        if isinstance(v, ChannelMap):
            _write(group.create_group(f.name), v)
        elif isinstance(v, np.ndarray):
            big = v.size > 1000
            group.create_dataset(f.name, data=v, **(dict(compression="gzip", compression_opts=4, shuffle=True) if big else {}))
        else:
            group.attrs[f.name] = v


def _read(group, cls):
    kw = {}
    for f in fields(cls):
        if f.name == "channels":
            kw[f.name] = _read(group["channels"], ChannelMap)
        elif f.name in group:
            kw[f.name] = group[f.name][()]
        else:
            kw[f.name] = group.attrs[f.name]
    return cls(**kw)


def save(path, cal, cor=None):
    """Write a calibration, and optionally the per-event corrections, to one HDF5 file."""
    import h5py
    with h5py.File(path, "w") as f:
        f.attrs["format"], f.attrs["version"] = "lappd_clean corrections", FORMAT_VERSION
        _write(f.create_group("calibration"), cal)
        if cor is not None:
            _write(f.create_group("events"), cor)


def load(path):
    """Returns (Calibration, Corrections or None)."""
    import h5py
    with h5py.File(path, "r") as f:
        if f.attrs.get("format") != "lappd_clean corrections" or f.attrs["version"] != FORMAT_VERSION:
            raise ValueError(f"{path} is not a version {FORMAT_VERSION} corrections file")
        return _read(f["calibration"], Calibration), (_read(f["events"], Corrections) if "events" in f else None)
