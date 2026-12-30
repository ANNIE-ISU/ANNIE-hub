"""Modular cleaning of LAPPD (PSEC4) waveforms. See FORMAT.md in the package folder for the output format."""
from .waveforms import ChannelMap, Waveforms
from .corrections import Calibration, Corrections, construct, FLAGS
from .pipeline import Config, learn, correct
