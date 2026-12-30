"""Measures how well the corrections work, on events that were not used to learn them."""
from dataclasses import replace
import numpy as np
from .corrections import construct, FLAGS
from .pipeline import Config, correct


def held_out(wf, cal):
    return ~np.isin(wf.event_id, cal.learned_from)


def noise(v, rows, window):
    """(68% half-width, RMS after limiting to +-15 mV) in mV: typical channel."""
    x = v[:, rows][:, :, window]
    lo, hi = np.percentile(x, [16, 84], axis=(0, 2))
    return float(np.median(hi - lo) / 2), float(np.median(np.sqrt((np.clip(x, -15, 15) ** 2).mean((0, 2)))))


def stages(data, cal, cor):
    """Waveforms after each correction, by switching the others off in the same formula."""
    zero = replace(cor, baseline=cor.baseline * 0, pickup_scale=cor.pickup_scale * 0, common=cor.common * 0,
                   patch_index=cor.patch_index[:0], patch_value=cor.patch_value[:0])
    yield "input", construct(data, cal, zero)
    a = replace(zero, baseline=cor.baseline)
    yield "+ baseline", construct(data, cal, a)
    a = replace(a, patch_index=cor.patch_index, patch_value=cor.patch_value)
    yield "+ spikes patched", construct(data, cal, a)
    a = replace(a, pickup_scale=cor.pickup_scale)
    yield "+ pickup shape", construct(data, cal, a)
    yield "+ side median", construct(data, cal, cor)


def report(wf, cal, max_events=1500, seed=0):
    """Text summary: noise after each stage, flags, and survival of simulated pulses."""
    ch, out = cal.channels, []
    test = np.where(held_out(wf, cal))[0]
    cor = correct(wf.select(test), cal)
    trig, none = cor.pickup_scale > 0, (cor.flags[:, 0] & FLAGS["no_trigger"]) > 0
    t0 = int(cal.trigger_position)
    late, early = slice(t0 - 35, min(t0 + 80, 249)), slice(t0 - 100, t0 - 45)
    side = [np.where(ch.is_strip & (ch.side == s))[0] for s in (0, 1)]
    out.append(f"LAPPD {cal.lappd_id}: {len(test)} held-out events, {trig.sum()} with a trigger pulse, {none.sum()} without")

    def subset(mask):
        i = np.where(mask)[0][:max_events]
        return wf.data[test[i]], correct(wf.select(test[i]), cal)

    out.append(f"{'mV: 68% half-width / RMS':26}{'pulse region: side 0':>22}{'side 1':>14}{'pickup region: side 0':>24}{'side 1':>14}")
    line = lambda name, v: f"{name:26}" + "".join(
        f"{'%.2f / %.2f' % noise(v, side[s], w):>{n}}" for (w, s, n) in ((early, 0, 22), (early, 1, 14), (late, 0, 24), (late, 1, 14)))
    data, c = subset(trig)
    out += [line(name, v) for name, v in stages(data, cal, c)]
    if none.sum() > 20:
        d2, c2 = subset(none)
        out.append(line("no-trigger events", construct(d2, cal, c2)))
    out.append("flagged channel traces: " + ", ".join(f"{k} {100 * ((cor.flags[:, ch.is_strip] & b) > 0).mean():.1f}%" for k, b in FLAGS.items()))
    for region, lo, hi in (("before the pickup", t0 - 90, t0 - 55), ("during the pickup", t0, t0 + 70)):
        kept = pulse_survival(wf.select(test[np.where(trig)[0][:max_events]]), cal, lo, hi, seed)
        out.append(f"simulated 30 mV pulse {region}: keeps {100 * np.median(kept):.1f}% of its height (5th percentile {100 * np.percentile(kept, 5):.1f}%)")
    return "\n".join(out)


def pulse_survival(wf, cal, lo, hi, seed=0):
    """Add a 30 mV pulse on five neighbouring strips, both ends, and see how much is left."""
    rng, n = np.random.default_rng(seed), len(wf)
    base = correct(wf, cal)
    strip, when = rng.integers(5, 24, n), rng.integers(lo, hi, n)
    shape = 30 * np.exp(-0.5 * ((np.arange(256)[None] - when[:, None]) / 6) ** 2)
    data, ev = wf.data.astype(np.float32).copy(), np.arange(n)
    for d, f in ((-2, .15), (-1, .5), (0, 1), (1, .5), (2, .15)):
        for s in (0, 30):
            row = strip + d + s
            sample = (base.start[ev, cal.channels.board[row]][:, None] + np.arange(256)) % 256
            data[ev[:, None], row[:, None], sample] += f * shape / wf.mv_per_unit
    with_pulse = replace(wf, data=data)
    diff = construct(data, cal, correct(with_pulse, cal)) - construct(wf.data, cal, base)
    return np.concatenate([diff[ev, strip, when], diff[ev, strip + 30, when]]) / 30
