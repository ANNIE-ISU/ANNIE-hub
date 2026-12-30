"""One function per physical effect. Each takes arrays and returns arrays; none knows about files.

Waveforms here are always [event, channel, time] in mV with the oldest sample first,
except in `trigger_edges`, which looks at the ring before time order is known."""
import numpy as np
from .waveforms import N


# --- finding time order --------------------------------------------------------

def trigger_edges(trace, rise_mv=100.0, fall_mv=150.0):
    """Find the trigger rise and the stopping point on the ring, for one trigger channel.

    trace [event, sample] in mV, any order. Returns (rise, seam), nan where not found.
    rise: position where the trace crosses rise_mv above its low level, interpolated.
    seam: position of the first sample after a one-sample fall of more than fall_mv,
          which only the jump from the newest to the oldest sample can produce."""
    ev = np.arange(len(trace))
    x = trace - np.percentile(trace, 20, axis=1, keepdims=True)
    before = np.roll(x, 1, 1)
    up = (x >= rise_mv) & (before < rise_mv)
    low = np.concatenate([x[:, -60:], x], 1) < rise_mv        # low samples in the preceding 60, around the ring
    count = np.cumsum(low, 1)
    preceding = count[:, 59:-1] - np.concatenate([np.zeros((len(x), 1), int), count[:, :N - 1]], 1)
    score = np.where(up, preceding, -1)
    j = score.argmax(1)
    a, b = before[ev, j], x[ev, j]
    rise = np.where(score[ev, j] > 30, (j - 1 + (rise_mv - a) / np.where(b == a, 1, b - a)) % N, np.nan)
    step = x - before
    k = step.argmin(1)
    return rise, np.where(step[ev, k] < -fall_mv, k, np.nan).astype(float)


def _circular_median(x):
    x = x[np.isfinite(x)]
    middle = np.angle(np.exp(2j * np.pi * x / N).mean()) * N / (2 * np.pi)
    return (middle + np.median((x - middle + N / 2) % N - N / 2)) % N


def learn_start(edges, shift, known, margin=4, default_lead=140, min_events=20):
    """Oldest-sample position for each board, and the time position of the trigger rise.

    edges: one (rise, seam) per board. shift, known [event, board]: rotation of each event.
    All boards get the same time from oldest sample to trigger, so that a given
    time position means the same thing on every channel. A board whose rotation is
    never known gets offset 0, which is not used: its events are placed by trigger edge."""
    leads, rises = [], []
    for b, (rise, seam) in enumerate(edges):
        if np.isfinite(rise).sum() < min_events:
            raise ValueError(f"board {b}: trigger edge found in only {np.isfinite(rise).sum()} events; cannot align")
        ahead = (rise - seam) % N                             # samples from the seam to the trigger
        if np.isfinite(ahead).sum() >= min_events:
            leads.append(np.nanpercentile(ahead, 5) - margin)   # start after nearly all observed seams
        use = known[:, b] & np.isfinite(rise)
        rises.append(_circular_median((rise - shift[:, b])[use]) if use.any() else None)
    lead = int(min(leads)) if leads else default_lead
    return np.array([0 if r is None else (int(round(r)) - lead) % N for r in rises]), float(lead)


def find_start(edges, shift, known, offset, lead, tolerance=3.0):
    """Oldest sample for every [event, board]. Uses the known rotation, else the trigger edge.

    Returns (start, edge disagrees, not alignable)."""
    start = (offset + shift) % N
    rise = np.stack([e[0] for e in edges], 1)
    has = np.isfinite(rise)
    from_edge = np.where(has, np.round(np.nan_to_num(rise) - lead), 0).astype(int) % N
    miss = has & known & (np.abs((rise - start - lead + N / 2) % N - N / 2) > tolerance)
    return np.where(known, start, from_edge), miss, ~known & ~has


# --- corrections -----------------------------------------------------------------

def find_spikes(v, size=25.0, neighbours=15.0):
    """One-sample spikes: far from the two neighbours, which agree with each other.

    Returns index [spike, 3] and the value to add to replace each by the neighbours' mean."""
    mean = (v[:, :, :-2] + v[:, :, 2:]) / 2
    off = v[:, :, 1:-1] - mean
    e, c, t = np.where((np.abs(off) > size) & (np.abs(v[:, :, :-2] - v[:, :, 2:]) < neighbours))
    return np.stack([e, c, t + 1], 1), -off[e, c, t]


def baseline(v, window, pulse_mv=8.0):
    """Median of the quiet period early in the recording, and whether a pulse is in it."""
    w = v[:, :, window[0]:window[1]]
    level = np.median(w, 2)
    smooth = (w[:, :, :-2] + w[:, :, 1:-1] + w[:, :, 2:]) / 3
    return level, (smooth.max(2) - level) > pulse_mv


def trigger_crossing(trace, level=100.0):
    """First upward crossing in time order, interpolated; nan if none. trace [event, time]."""
    up = (trace[:, 1:] >= level) & (trace[:, :-1] < level)
    j, ev = up.argmax(1), np.arange(len(trace))
    a, b = trace[ev, j], trace[ev, j + 1]
    return np.where(up.any(1), j + (level - a) / np.where(b == a, 1, b - a), np.nan)


def turn_on(position, ramp=5):
    """0 before `position`, 1 after, with a short linear ramp. None means everywhere."""
    if position is None:
        return np.ones(N, np.float32)
    return np.clip((np.arange(N) - position) / ramp + 0.5, 0, 1).astype(np.float32)


def learn_pickup(v):
    """Average trigger-pickup shape [channel, time]: the median ignores pulses."""
    return np.median(v, 0).astype(np.float32)


def common_weights(pickup, strips, side, min_fraction):
    """1 for strips that share the pickup; 0 for dead or edge strips that do not."""
    size = np.ptp(pickup, 1)
    w = np.zeros(len(size), np.float32)
    for s in (0, 1):
        on = strips & (side == s)
        w[on] = size[on] >= min_fraction * np.median(size[on])
    return w


def common_signal(v, weight, side):
    """Median across the weighted strips on each side: [event, side, time]."""
    return np.stack([np.median(v[:, (side == s) & (weight > 0)], 1) for s in (0, 1)], 1).astype(np.float32)


def learn_pedestal(v, cell, clip=6.0, min_bins=3):
    """Mean residual for each [channel, cell], from waveforms with everything else removed.

    A pattern fixed in time is removed first, so events must have several different
    rotations; otherwise cells and times cannot be told apart and zeros are returned.
    A pattern that repeats every 32 cells looks fixed in time and cannot be seen."""
    out = np.zeros(v.shape[1:], np.float32)
    for c in range(v.shape[1]):
        ok = cell[:, c, 0] >= 0
        if ok.sum() == 0 or len(np.unique(cell[ok, c, 0])) < min_bins:
            continue
        x = np.clip(v[ok, c], -clip, clip)
        x = x - x.mean(0)
        k = cell[ok, c].ravel()
        total = np.bincount(k, x.ravel(), N) / np.maximum(np.bincount(k, minlength=N), 1)
        out[c] = total - total.mean()
    return out
