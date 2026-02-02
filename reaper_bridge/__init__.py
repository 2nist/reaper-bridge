"""
reaper-bridge: Python-to-REAPER automation bridge

Provides Python API for REAPER DAW automation via ReaScript generation
and OSC communication.
"""

from .reascript import ReaScriptGenerator, generate_reascript
from .osc_client import ReaperOSC, OSCConnection
from .tracks import Track, TrackCollection

__version__ = "1.0.0"
__all__ = [
    "ReaScriptGenerator",
    "generate_reascript",
    "ReaperOSC",
    "OSCConnection",
    "Track",
    "TrackCollection",
]
