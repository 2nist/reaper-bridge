"""
OSC client for real-time REAPER communication.

Sends OSC messages to REAPER's built-in OSC server for live automation.
"""

from typing import Any, Optional
from pythonosc import udp_client
from pythonosc.osc_message_builder import OscMessageBuilder


class OSCConnection:
    """OSC connection to REAPER."""

    def __init__(self, host: str = "127.0.0.1", port: int = 9000):
        """
        Initialize OSC connection.

        Args:
            host: REAPER OSC server host (default: localhost)
            port: REAPER OSC server port (default: 9000)
        """
        self.host = host
        self.port = port
        self._client = udp_client.SimpleUDPClient(host, port)

    def send(self, address: str, *args: Any) -> None:
        """
        Send OSC message to REAPER.

        Args:
            address: OSC address (e.g., "/track/1/volume")
            *args: Message arguments
        """
        self._client.send_message(address, list(args))


class ReaperOSC:
    """High-level OSC API for REAPER automation."""

    def __init__(self, connection: Optional[OSCConnection] = None):
        """
        Initialize REAPER OSC controller.

        Args:
            connection: OSCConnection instance (creates new if None)
        """
        self.connection = connection or OSCConnection()

    def set_track_volume(self, track_number: int, volume: float) -> None:
        """
        Set track volume (0.0-1.0 linear).

        Args:
            track_number: Track number (1-based, as shown in REAPER UI)
            volume: Volume level (0.0 = -inf dB, 0.5 = -6 dB, 1.0 = 0 dB)
        """
        self.connection.send(f"/track/{track_number}/volume", volume)

    def set_track_pan(self, track_number: int, pan: float) -> None:
        """
        Set track pan (-1.0 to 1.0).

        Args:
            track_number: Track number (1-based)
            pan: Pan position (-1.0 = full left, 0.0 = center, 1.0 = full right)
        """
        self.connection.send(f"/track/{track_number}/pan", pan)

    def set_track_mute(self, track_number: int, mute: bool) -> None:
        """
        Mute or unmute track.

        Args:
            track_number: Track number (1-based)
            mute: True to mute, False to unmute
        """
        self.connection.send(f"/track/{track_number}/mute", 1 if mute else 0)

    def set_track_solo(self, track_number: int, solo: bool) -> None:
        """
        Solo or unsolo track.

        Args:
            track_number: Track number (1-based)
            solo: True to solo, False to unsolo
        """
        self.connection.send(f"/track/{track_number}/solo", 1 if solo else 0)

    def set_track_name(self, track_number: int, name: str) -> None:
        """
        Set track name.

        Args:
            track_number: Track number (1-based)
            name: New track name
        """
        self.connection.send(f"/track/{track_number}/name", name)

    def play(self) -> None:
        """Start playback."""
        self.connection.send("/play", 1)

    def stop(self) -> None:
        """Stop playback."""
        self.connection.send("/stop", 1)

    def record(self) -> None:
        """Start recording."""
        self.connection.send("/record", 1)

    def set_tempo(self, bpm: float) -> None:
        """
        Set project tempo.

        Args:
            bpm: Beats per minute
        """
        self.connection.send("/tempo/raw", bpm)

    def set_time_signature(self, numerator: int, denominator: int) -> None:
        """
        Set time signature.

        Args:
            numerator: Beats per bar (e.g., 4)
            denominator: Note value per beat (e.g., 4 for quarter notes)
        """
        self.connection.send("/time_signature", numerator, denominator)
