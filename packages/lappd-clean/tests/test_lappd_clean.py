"""Tests for lappd_clean on simulated raw data with known answers. Run: python -m unittest -v"""
import os
import tempfile
import unittest
from dataclasses import replace
import numpy as np
from lappd_clean import Calibration, Config, Corrections, FLAGS, Waveforms, construct, correct, learn
from lappd_clean import corrections, steps
from lappd_clean.waveforms import ChannelMap, UNKNOWN

LEAD = 140          # true samples from the oldest sample to the trigger
OFFSET = np.array([37, 201])    # true oldest cell for trigger bin 0, on each board


def simulate(n=600, seed=0, no_trigger=40):
    """Raw ADC counts in physical cell order, plus the truth."""
    rng = np.random.default_rng(seed)
    ch, t = ChannelMap.annie(), np.arange(256)
    ped = 1800 + rng.normal(0, 55, (60, 256))
    strength = np.where(ch.is_strip, np.where(ch.side == 1, 7.0, 3.5), 0)
    wobble = np.where(t > LEAD - 20, np.sin((t - LEAD + 20) / 14), 0)
    pickup = strength[:, None] * wobble
    base = rng.normal(0, 3, (n, 60))
    pulses = np.zeros((n, 60, 256))
    strip, when = rng.integers(3, 26, n), rng.integers(50, 85, n)
    for s in (0, 30):
        pulses[np.arange(n), strip + s] = 40 * np.exp(-0.5 * ((t - when[:, None]) / 6) ** 2)
    trig = np.ones(n)
    trig[:no_trigger] = 0
    mv = pulses + trig[:, None, None] * pickup
    mv[:, ch.trigger] += (trig[:, None] * 280 / (1 + np.exp(-(t - LEAD) / 1.5)))[:, None]
    mv += base[:, :, None] + rng.normal(0, 1, mv.shape)
    bins = rng.integers(0, 8, (n, 2))
    start = (32 * bins + OFFSET) % 256
    cell = (start[:, ch.board, None] + t) % 256
    counts = np.empty_like(mv)
    np.put_along_axis(counts, cell, mv / -0.3, 2)
    counts = np.clip(np.round(counts + ped), 0, 4095).astype(np.uint16)
    wf = Waveforms(counts, "cell", bins, np.arange(n) + 1000, 39, ch, mv_per_unit=-0.3, pedestal_subtracted=False)
    return wf, dict(ped=ped, pickup=pickup, base=base, pulses=pulses, start=start, trig=trig, strip=strip, when=when)


class RawData(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.wf, cls.truth = simulate()
        cls.ped = cls.truth["ped"] + np.random.default_rng(9).normal(0, 1, (60, 256))     # imperfect pedestal file
        cls.cal = learn(cls.wf, pedestal=cls.ped)
        cls.cor = correct(cls.wf, cls.cal)
        cls.clean = construct(cls.wf.data, cls.cal, cls.cor)
        cls.strips = np.where(cls.wf.channels.is_strip)[0]

    def test_finds_oldest_sample(self):
        error = (self.cor.start - self.truth["start"] + 128) % 256 - 128
        self.assertEqual(len(np.unique(error)), 1)              # the same on both boards and in every event
        self.assertTrue(0 <= error[0, 0] <= 8, error[0, 0])     # just after the true seam

    def test_recovers_pulses(self):
        delay = int((self.cor.start - self.truth["start"])[0, 0] % 256)
        want = self.truth["pulses"][:, self.strips, delay:]
        got = self.clean[:, self.strips, :256 - delay]
        self.assertLess(np.sqrt(((got - want) ** 2).mean()), 1.25)      # noise is 1 mV, rounding 0.09
        self.assertLess(abs((got - want).mean()), 0.05)

    def test_improves_pedestals(self):
        def error(p):
            d = (p - self.truth["ped"])[self.strips]
            return (d - d.mean(1, keepdims=True)).std()
        self.assertLess(error(self.cal.pedestal), 0.6 * error(self.ped))

    def test_pedestals_from_scratch(self):
        cal = learn(self.wf)
        clean = construct(self.wf.data, cal, correct(self.wf, cal))
        self.assertLess(np.abs(clean[:, self.strips] - self.clean[:, self.strips]).std(), 0.6)

    def test_no_trigger_events(self):
        none = self.truth["trig"] == 0
        self.assertTrue((self.cor.pickup_scale[none] == 0).all())
        self.assertTrue((self.cor.pickup_scale[~none] == 1).all())
        self.assertTrue((self.cor.flags[none] & FLAGS["no_trigger"]).all())

    def test_board_without_trigger_bin_uses_the_edge(self):
        bins = self.wf.trigger_bin.copy()
        bins[:, 1] = UNKNOWN
        wf = replace(self.wf, trigger_bin=bins)
        cor = correct(wf, self.cal)
        has = self.truth["trig"] == 1
        d = (cor.start[has, 1] - self.cor.start[has, 1] + 128) % 256 - 128
        self.assertLessEqual(np.abs(d).max(), 1)
        self.assertTrue((cor.flags[~has][:, wf.channels.board == 1] & FLAGS["not_aligned"]).all())
        self.assertFalse((cor.flags[has] & FLAGS["not_aligned"]).any())

    def test_learning_when_a_board_never_has_a_trigger_bin(self):
        bins = self.wf.trigger_bin.copy()
        bins[:, 1] = UNKNOWN
        wf = replace(self.wf, trigger_bin=bins)
        cal = learn(wf, pedestal=self.ped)
        cor = correct(wf, cal)
        has = self.truth["trig"] == 1
        d = construct(wf.data, cal, cor)[has][:, self.strips] - self.clean[has][:, self.strips]
        self.assertLess(d.std(), 0.6)

    def test_wrong_trigger_bin_is_flagged(self):
        bins = self.wf.trigger_bin.copy()
        bins[100, 0] = (bins[100, 0] + 3) % 8
        cor = correct(replace(self.wf, trigger_bin=bins), self.cal)
        self.assertTrue((cor.flags[100][self.wf.channels.board == 0] & FLAGS["edge_mismatch"]).all())
        self.assertEqual(((cor.flags[self.truth["trig"] == 1] & FLAGS["edge_mismatch"]) > 0).any(1).sum(), 1)

    def test_spike_is_patched_and_pulses_are_not(self):
        data = self.wf.data.copy()
        data[200, 7, 90] -= 300                                 # +90 mV in one cell
        cor = correct(replace(self.wf, data=data), self.cal)
        self.assertEqual(cor.patch_index[:, :2].tolist(), [[200, 7]])
        self.assertLess(np.abs(construct(data, self.cal, cor)[200, 7] - self.clean[200, 7]).max(), 6)
        self.assertEqual(len(self.cor.patch_index), 0)

    def test_aligned_file_gives_the_same_answer(self):
        """The same events, rotated as older software did, must clean to the same waveforms."""
        b = self.wf.channels.board
        shift = 32 * self.wf.trigger_bin[:, b]
        i = (np.arange(256) + shift[:, :, None]) % 256
        cell_ped = self.ped
        mv = (np.take_along_axis(self.wf.data, i, 2) - cell_ped[np.arange(60)[None, :, None], i]) * -0.3
        wf = replace(self.wf, data=mv.astype(np.float32), order="aligned", mv_per_unit=1.0, pedestal_subtracted=True)
        cal = learn(wf)
        clean = construct(wf.data, cal, correct(wf, cal))
        self.assertLess(np.abs(clean[:, self.strips] - self.clean[:, self.strips]).max(), 1e-2)

    def test_file_round_trip(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "c.h5")
            corrections.save(path, self.cal, self.cor)
            cal, cor = corrections.load(path)
        np.testing.assert_array_equal(construct(self.wf.data, cal, cor), self.clean)
        self.assertEqual((cal.lappd_id, cal.order, cal.config), (39, "cell", self.cal.config))

    def test_split_and_join(self):
        parts = [self.cor.select(0, 250), self.cor.select(250, 600)]
        np.testing.assert_array_equal(Corrections.join(parts).start, self.cor.start)
        np.testing.assert_array_equal(construct(self.wf.data[250:], self.cal, parts[1]), self.clean[250:])

    def test_calibration_for_another_lappd_is_refused(self):
        with self.assertRaises(ValueError):
            correct(replace(self.wf, lappd_id=58), self.cal)
        with self.assertRaises(ValueError):
            correct(replace(self.wf, order="aligned"), self.cal)


class Formula(unittest.TestCase):
    def test_matches_a_plain_loop(self):
        """construct() against the formula in FORMAT.md, written out one sample at a time."""
        rng, ch = np.random.default_rng(1), ChannelMap.annie()
        data = rng.integers(0, 4000, (2, 60, 256))
        cal = Calibration(1, ch, rng.normal(-.3, .01, (60, 256)), rng.normal(1800, 50, (60, 256)), rng.normal(0, 5, (60, 256)),
                          rng.random(60), np.zeros(2, int), 140., np.full((60, 256), .1), np.zeros(0, int), "cell")
        cor = Corrections(np.arange(2), rng.integers(0, 256, (2, 2)), rng.integers(0, 256, (2, 2)), rng.normal(0, 3, (2, 60)),
                          np.array([1., 0.]), rng.normal(0, 3, (2, 2, 256)), np.array([140., np.nan]), np.zeros((2, 60), int),
                          np.array([[1, 4, 200]]), np.array([12.5]))
        got = construct(data, cal, cor)
        for e, c, t in [(0, 0, 0), (0, 59, 255), (1, 4, 200), (1, 33, 17), (0, 20, 100)]:
            i = (cor.start[e, ch.board[c]] + t) % 256
            k = (i + cor.cell_offset[e, ch.board[c]]) % 256
            want = (cal.scale[c, k] * (data[e, c, i] - cal.pedestal[c, k]) - cor.baseline[e, c]
                    - cor.pickup_scale[e] * cal.pickup[c, t] - cal.common_weight[c] * cor.common[e, ch.side[c], t]
                    + (12.5 if (e, c, t) == (1, 4, 200) else 0))
            self.assertAlmostEqual(got[e, c, t], want, places=2)
        times = corrections.sample_times(cal, cor)
        self.assertAlmostEqual(times[0, 5, 140], 0, places=6)
        self.assertAlmostEqual(times[0, 5, 150], 1.0, places=6)

    def test_pedestals_need_several_rotations(self):
        v = np.random.default_rng(0).normal(0, 1, (20, 1, 256))
        cell = np.broadcast_to(np.arange(256), v.shape)
        self.assertEqual(np.abs(steps.learn_pedestal(v, cell)).max(), 0)


if __name__ == "__main__":
    unittest.main()
