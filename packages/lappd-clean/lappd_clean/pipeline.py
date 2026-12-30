"""Puts the steps together: `learn` a Calibration from a run, then `correct` events with it."""
from dataclasses import asdict, dataclass, replace
import json
import numpy as np
from . import steps
from .corrections import Calibration, Corrections, FLAGS, indices, to_mv
from .waveforms import N, BIN, UNKNOWN


@dataclass
class Config:
    baseline_window: tuple = (5, 35)    # time positions, counted from the oldest sample
    spike_mv: float = 25.0              # None turns spike patching off
    trigger_mv: float = 150.0           # pulse height for a clear trigger
    no_trigger_mv: float = 30.0         # below this there is no trigger
    pickup_lead_ns: float = 3.0         # start pickup corrections this long before the trigger; None = whole trace
    common_mode: bool = True            # subtract what the strips on a side share
    common_min_fraction: float = 0.3    # leave out strips with less than this share of the usual pickup
    residual_pedestal: bool = True
    learn_every: int = 2                # learn from every 2nd usable event; the rest are for checking
    max_learn_events: int = 4000        # limits memory use
    chunk: int = 500                    # events corrected at a time


def _shift(wf):
    """Known rotation of each [event, board], and whether it is known."""
    if wf.order == "aligned":                       # already lined up by older software
        return np.zeros_like(wf.trigger_bin), np.ones(wf.trigger_bin.shape, bool)
    known = wf.trigger_bin != UNKNOWN
    return np.where(known, BIN * wf.trigger_bin, 0), known


def _edges(wf, cal):
    """Trigger edges for each board, using pedestal-subtracted traces in input order."""
    zero = np.zeros_like(wf.trigger_bin)
    sample, cell = indices(zero, wf.cell_offset(), cal.channels)
    rows = cal.channels.trigger
    small = replace(cal, pedestal=cal.pedestal[rows], scale=cal.scale[rows])
    v = to_mv(wf.data[:, rows], sample[:, rows], cell[:, rows], small)
    return [steps.trigger_edges(v[:, b]) for b in range(len(rows))]


def _first_look(wf, cal, cfg):
    """Everything up to and including the baseline."""
    shift, known = _shift(wf)
    start, mismatch, lost = steps.find_start(_edges(wf, cal), shift, known, cal.start_offset, cal.trigger_position)
    offset = wf.cell_offset()
    sample, cell = indices(start, offset, cal.channels)
    v = to_mv(wf.data, sample, cell, cal)
    index, value = np.zeros((0, 3), int), np.zeros(0, np.float32)
    if cfg.spike_mv:
        index, value = steps.find_spikes(v, cfg.spike_mv)
        keep = cal.channels.is_strip[index[:, 1]]       # trigger edges are real
        index, value = index[keep], value[keep]
        v[tuple(index.T)] += value
    level, busy = steps.baseline(v, cfg.baseline_window)
    v -= level[:, :, None]
    height = v[:, cal.channels.trigger[-1]].max(1)
    return dict(v=v, start=start, offset=offset, cell=cell, index=index, value=value, level=level, busy=busy,
                height=height, mismatch=mismatch, lost=lost)


def learn(wf, cfg=Config(), pedestal=None):
    """Measure the run's repeating distortions. `pedestal` [channel, cell] is in input units.

    Without one, raw data get a first estimate from the median of each cell over events."""
    ch = wf.channels
    n_ch = len(ch.strip)
    if pedestal is None:
        pedestal = np.zeros((n_ch, N), np.float32)
        if not wf.pedestal_subtracted:
            if wf.order != "cell":
                raise ValueError("pedestals can only be learned from scratch in cell order")
            pick = np.linspace(0, len(wf) - 1, min(len(wf), cfg.max_learn_events)).astype(int)
            pedestal = np.stack([np.median(wf.data[pick, c], 0) for c in range(n_ch)]).astype(np.float32)
    cal = Calibration(
        lappd_id=wf.lappd_id, channels=ch, scale=np.full((n_ch, N), wf.mv_per_unit, np.float32),
        pedestal=np.array(pedestal, np.float32), pickup=np.zeros((n_ch, N), np.float32),
        common_weight=np.zeros(n_ch, np.float32), start_offset=np.zeros(len(ch.trigger), int),
        trigger_position=0.0, cell_width_ns=np.full((n_ch, N), 25.0 / N, np.float32),
        learned_from=np.zeros(0, int), order=wf.order, source=wf.source, config=json.dumps(asdict(cfg)))

    shift, known = _shift(wf)
    cal.start_offset, cal.trigger_position = steps.learn_start(_edges(wf, cal), shift, known)

    height = np.concatenate([_first_look(wf.select(slice(i, i + cfg.chunk)), cal, cfg)["height"]
                             for i in range(0, len(wf), cfg.chunk)])
    use = np.where(height > cfg.trigger_mv)[0][::cfg.learn_every][:cfg.max_learn_events]
    if len(use) < 50:
        raise ValueError(f"only {len(use)} events with a clear trigger pulse; need at least 50 to learn from")
    look = _first_look(wf.select(use), cal, cfg)
    v = look["v"]
    cal.learned_from = np.asarray(wf.event_id)[use]

    position = np.nanmedian(steps.trigger_crossing(v[:, ch.trigger[-1]]))
    cal.trigger_position = float(position)
    gate = steps.turn_on(None if cfg.pickup_lead_ns is None else position - cfg.pickup_lead_ns * N / 25.0)
    full = steps.learn_pickup(v)
    full[ch.trigger] = 0                                    # leave the trigger signals themselves alone
    cal.pickup = full * gate
    if cfg.common_mode:
        cal.common_weight = steps.common_weights(full, ch.is_strip, ch.side, cfg.common_min_fraction)

    if cfg.residual_pedestal:
        r = v - full
        if cfg.common_mode:
            r -= cal.common_weight[None, :, None] * steps.common_signal(r, cal.common_weight, ch.side)[:, ch.side]
        extra = steps.learn_pedestal(r, look["cell"])
        extra[~ch.is_strip] = 0
        cal.pedestal = cal.pedestal + extra / wf.mv_per_unit
    return cal


def _correct_chunk(wf, cal, cfg):
    ch = cal.channels
    s = _first_look(wf, cal, cfg)
    v = s["v"]
    amp = (s["height"] > cfg.trigger_mv).astype(np.float32)
    v -= amp[:, None, None] * cal.pickup
    common = np.zeros((len(wf), 2, N), np.float32)
    if cal.common_weight.any():
        gate = steps.turn_on(None if cfg.pickup_lead_ns is None else
                             cal.trigger_position - cfg.pickup_lead_ns * N / 25.0)
        common = steps.common_signal(v, cal.common_weight, ch.side) * gate
    flags = np.zeros(wf.data.shape[:2], np.uint16)
    none = s["height"] < cfg.no_trigger_mv
    flags[none] |= FLAGS["no_trigger"]
    flags[(amp == 0) & ~none] |= FLAGS["weak_trigger"]
    flags[s["mismatch"][:, ch.board]] |= FLAGS["edge_mismatch"]
    flags[s["lost"][:, ch.board]] |= FLAGS["not_aligned"]
    flags[s["busy"]] |= FLAGS["pulse_in_baseline"]
    flags[s["offset"][:, ch.board] == UNKNOWN] |= FLAGS["no_pedestal"]
    np.bitwise_or.at(flags, tuple(s["index"][:, :2].T), np.uint16(FLAGS["spike"]))
    time = steps.trigger_crossing(v[:, ch.trigger[-1]])
    return Corrections(np.asarray(wf.event_id), s["start"].astype(np.int16), s["offset"].astype(np.int16),
                       s["level"].astype(np.float32), amp, common, np.where(amp > 0, time, np.nan).astype(np.float32),
                       flags, s["index"].astype(np.int32), s["value"].astype(np.float32))


def correct(wf, cal, cfg=None):
    """Per-event corrections for every event. Uses the settings stored in the calibration."""
    if wf.lappd_id != cal.lappd_id or wf.order != cal.order:
        raise ValueError(f"calibration is for LAPPD {cal.lappd_id} in {cal.order} order, "
                         f"data are LAPPD {wf.lappd_id} in {wf.order} order")
    cfg = cfg or Config(**json.loads(cal.config))
    return Corrections.join([_correct_chunk(wf.select(slice(i, i + cfg.chunk)), cal, cfg)
                             for i in range(0, len(wf), cfg.chunk)])
