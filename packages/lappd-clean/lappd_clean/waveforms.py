"""The common input format. Every reader produces a `Waveforms`; nothing else reads files.

The three sample orders (never use a bare "sample number"):
  cell     physical PSEC4 cell 0-255                      (raw files)
  aligned  rotated by older software so the trigger edge
           is at the same number in every event           (ANNIETree files)
  time     position 0 is the OLDEST sample in the event   (used inside the pipeline)
"""
from dataclasses import dataclass, field, fields
import numpy as np

N = 256                 # samples per channel
BIN = 32                # cells per trigger-clock bin (320 MHz trigger, 8 bins)
UNKNOWN = -1            # trigger bin or cell offset not known


@dataclass
class ChannelMap:
    """What each waveform row is. All arrays have one value per channel."""
    strip: np.ndarray       # strip number; -1 for a channel that is not a strip
    side: np.ndarray        # 0 or 1
    board: np.ndarray       # readout board, 0 or 1
    trigger: np.ndarray     # for each board, the row carrying its trigger signal

    @property
    def is_strip(self):
        return self.strip >= 0

    @classmethod
    def annie(cls):
        """Rows 0-29 are side 0 and 30-59 side 1; row r and r+30 are ends of one strip.

        The split of strips 1-14 / 15-28 between boards is inferred from run 5154."""
        r = np.arange(60)
        s = r % 30
        return cls(strip=np.where((s >= 1) & (s <= 28), s, -1), side=r // 30,
                   board=(s >= 15).astype(int), trigger=np.array([30, 59]))


@dataclass
class Waveforms:
    data: np.ndarray            # [event, channel, sample]
    order: str                  # "cell" or "aligned"
    trigger_bin: np.ndarray     # [event, board] last 3 timestamp bits (0-7), or UNKNOWN
    event_id: np.ndarray        # [event] number that identifies the event in its source file
    lappd_id: int
    channels: ChannelMap = field(default_factory=ChannelMap.annie)
    mv_per_unit: float = 1.0    # signed: -0.3 for raw ADC counts, where pulses go down
    pedestal_subtracted: bool = True
    source: str = ""

    def __post_init__(self):
        n, c, s = self.data.shape
        if self.order not in ("cell", "aligned"):
            raise ValueError(f"order must be 'cell' or 'aligned', not {self.order!r}")
        if s != N or c != len(self.channels.strip):
            raise ValueError(f"expected {len(self.channels.strip)} channels x {N} samples, got {c} x {s}")
        nb = len(self.channels.trigger)
        self.trigger_bin = np.asarray(self.trigger_bin)
        if self.trigger_bin.shape != (n, nb) or len(self.event_id) != n:
            raise ValueError("trigger_bin must be [event, board] and event_id [event]")
        if ((self.trigger_bin < UNKNOWN) | (self.trigger_bin > 7)).any():
            raise ValueError("trigger_bin must be 0-7, or -1 if unknown")

    def __len__(self):
        return len(self.data)

    def select(self, index):
        kw = {f.name: getattr(self, f.name) for f in fields(self)}
        kw.update(data=self.data[index], trigger_bin=self.trigger_bin[index], event_id=self.event_id[index])
        return Waveforms(**kw)

    def cell_offset(self):
        """[event, board] such that cell = (sample + offset) % 256; UNKNOWN if not recoverable.

        For aligned files the true offset includes an unknown constant, so cells
        are self-consistent within a file but cell 0 is not physical cell 0."""
        if self.order == "cell":
            return np.zeros_like(self.trigger_bin)
        return np.where(self.trigger_bin == UNKNOWN, UNKNOWN, BIN * self.trigger_bin)
