"""
Track abstraction for REAPER automation.

Provides high-level Python objects for REAPER tracks.
"""

from typing import List, Optional, Dict, Any
from .osc_client import ReaperOSC


class Track:
    """Represents a REAPER track."""

    def __init__(
        self,
        track_number: int,
        osc_client: Optional[ReaperOSC] = None,
        name: str = "",
    ):
        """
        Initialize track.

        Args:
            track_number: Track number (1-based, as in REAPER UI)
            osc_client: ReaperOSC instance for live control
            name: Track name
        """
        self.track_number = track_number
        self.osc = osc_client
        self.name = name
        self._volume = 1.0
        self._pan = 0.0
        self._mute = False
        self._solo = False

    def set_volume(self, volume: float) -> "Track":
        """
        Set track volume (0.0-1.0).

        Args:
            volume: Volume level

        Returns:
            Self for method chaining
        """
        self._volume = volume
        if self.osc:
            self.osc.set_track_volume(self.track_number, volume)
        return self

    def set_pan(self, pan: float) -> "Track":
        """
        Set track pan (-1.0 to 1.0).

        Args:
            pan: Pan position

        Returns:
            Self for method chaining
        """
        self._pan = pan
        if self.osc:
            self.osc.set_track_pan(self.track_number, pan)
        return self

    def mute(self) -> "Track":
        """Mute this track."""
        self._mute = True
        if self.osc:
            self.osc.set_track_mute(self.track_number, True)
        return self

    def unmute(self) -> "Track":
        """Unmute this track."""
        self._mute = False
        if self.osc:
            self.osc.set_track_mute(self.track_number, False)
        return self

    def solo(self) -> "Track":
        """Solo this track."""
        self._solo = True
        if self.osc:
            self.osc.set_track_solo(self.track_number, True)
        return self

    def unsolo(self) -> "Track":
        """Unsolo this track."""
        self._solo = False
        if self.osc:
            self.osc.set_track_solo(self.track_number, False)
        return self

    def set_name(self, name: str) -> "Track":
        """
        Set track name.

        Args:
            name: New track name

        Returns:
            Self for method chaining
        """
        self.name = name
        if self.osc:
            self.osc.set_track_name(self.track_number, name)
        return self

    def to_dict(self) -> Dict[str, Any]:
        """Export track state as dictionary."""
        return {
            "track_number": self.track_number,
            "name": self.name,
            "volume": self._volume,
            "pan": self._pan,
            "mute": self._mute,
            "solo": self._solo,
        }


class TrackCollection:
    """Collection of tracks with batch operations."""

    def __init__(self, osc_client: Optional[ReaperOSC] = None):
        """
        Initialize track collection.

        Args:
            osc_client: ReaperOSC instance for live control
        """
        self.osc = osc_client
        self.tracks: List[Track] = []

    def add_track(self, name: str = "") -> Track:
        """
        Add a new track.

        Args:
            name: Track name

        Returns:
            New Track instance
        """
        track_number = len(self.tracks) + 1
        track = Track(track_number, self.osc, name)
        self.tracks.append(track)
        return track

    def get_track(self, track_number: int) -> Optional[Track]:
        """
        Get track by number (1-based).

        Args:
            track_number: Track number

        Returns:
            Track instance or None
        """
        if 1 <= track_number <= len(self.tracks):
            return self.tracks[track_number - 1]
        return None

    def mute_all(self) -> None:
        """Mute all tracks."""
        for track in self.tracks:
            track.mute()

    def unmute_all(self) -> None:
        """Unmute all tracks."""
        for track in self.tracks:
            track.unmute()

    def reset_all_volumes(self, volume: float = 1.0) -> None:
        """
        Reset all track volumes.

        Args:
            volume: Target volume (default: 1.0 = 0dB)
        """
        for track in self.tracks:
            track.set_volume(volume)

    def to_dict(self) -> List[Dict[str, Any]]:
        """Export all tracks as list of dictionaries."""
        return [track.to_dict() for track in self.tracks]
