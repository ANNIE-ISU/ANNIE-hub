"""Turn files into `Waveforms`. To support a new format, add one function and register it."""
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from .waveforms import Waveforms, UNKNOWN

ROW_BLOCK = {64: 0, 58: 1, 39: 2}       # which block of 60 rows each LAPPD uses


def _annietree_baskets(job):
    import uproot
    path, block, baskets = job
    branch = uproot.open(path)["Event"]["LAPPDWaveform"]
    ids, out = [], []
    for number, first, entries in baskets:
        basket = branch.basket(number)
        for e in entries:
            a, b = basket.byte_offsets[e - first], basket.byte_offsets[e - first + 1]
            raw = basket.data[a:b]                  # 6-byte header, count, 180 x (count, 256 doubles)
            rows = raw[10:].reshape(180, 2052) if len(raw) == 10 + 180 * 2052 else None
            if rows is None or not (rows[:, :4].copy().view(">i4") == 256).all():
                raise ValueError(f"entry {e}: LAPPDWaveform is not 180 x 256")
            wave = rows[60 * block:60 * (block + 1), 4:].copy().view(">f8")
            if wave.any():
                ids.append(e)
                out.append(wave.astype(np.float32))
    return ids, out


def read_annietree(path, lappd_id, max_events=None, workers=5):
    """Processed ANNIETree file: mV, pedestal-subtracted, trigger-aligned.

    Only one board's timestamp is available. It matches strips 1-14 (board 0)."""
    import uproot
    tree = uproot.open(path)["Event"]
    entries = np.where(tree["HasLAPPD"].array(library="np") == 1)[0]
    lappds = tree["LAPPD_ID"].array(library="np")
    entries = np.array([e for e in entries if lappd_id in lappds[e]])[:max_events]
    if not len(entries):
        raise ValueError(f"no events with LAPPD {lappd_id} in {path}")
    branch, jobs = tree["LAPPDWaveform"], []
    for i in range(branch.num_baskets):
        a, b = branch.basket_entry_start_stop(i)
        if len(k := entries[(entries >= a) & (entries < b)]):
            jobs.append((i, int(a), k.tolist()))
    with ProcessPoolExecutor(workers) as pool:
        parts = list(pool.map(_annietree_baskets,
                              [(path, ROW_BLOCK[lappd_id], jobs[i::8 * workers]) for i in range(8 * workers)]))
    ids = np.array([e for p in parts for e in p[0]])
    order = np.argsort(ids)
    data = np.stack([w for p in parts for w in p[1]])[order]
    ids = ids[order]
    stamps = tree["LAPPD_Timestamp_Raw"].array(library="np")
    bits = np.array([int(stamps[e][list(lappds[e]).index(lappd_id)]) % 8 for e in ids])
    return Waveforms(data, "aligned", np.stack([bits, np.full(len(bits), UNKNOWN)], 1), ids,
                     lappd_id, source=str(path))


def read_raw(path, lappd_id, max_events=None):
    """New raw format: fill this in when a sample file is available. It should return

        Waveforms(data=counts, order="cell", trigger_bin=bits for both boards,
                  event_id=..., lappd_id=lappd_id, mv_per_unit=-0.3, pedestal_subtracted=False)
    """
    raise NotImplementedError("the raw file format is not defined yet; see the docstring")


READERS = {"annietree": read_annietree, "raw": read_raw}
