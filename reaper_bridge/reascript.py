"""
ReaScript (Lua) code generation from Python.

Generate .lua scripts for REAPER automation programmatically.
"""

from typing import List, Dict, Any, Optional
from pathlib import Path


class ReaScriptGenerator:
    """Generate ReaScript (Lua) code from Python commands."""

    def __init__(self):
        """Initialize ReaScript generator."""
        self.commands = []
        self._indent_level = 0

    def add_command(self, lua_code: str) -> "ReaScriptGenerator":
        """
        Add a raw Lua command.

        Args:
            lua_code: Lua code string

        Returns:
            Self for method chaining
        """
        indent = "  " * self._indent_level
        self.commands.append(f"{indent}{lua_code}")
        return self

    def add_comment(self, comment: str) -> "ReaScriptGenerator":
        """Add a Lua comment."""
        indent = "  " * self._indent_level
        self.commands.append(f"{indent}-- {comment}")
        return self

    def indent(self) -> "ReaScriptGenerator":
        """Increase indentation level."""
        self._indent_level += 1
        return self

    def dedent(self) -> "ReaScriptGenerator":
        """Decrease indentation level."""
        self._indent_level = max(0, self._indent_level - 1)
        return self

    def create_track(self, name: str, index: Optional[int] = None) -> "ReaScriptGenerator":
        """
        Generate code to create a new track.

        Args:
            name: Track name
            index: Optional track index (0-based)

        Returns:
            Self for method chaining
        """
        self.add_comment(f"Create track: {name}")
        if index is not None:
            self.add_command(f'reaper.InsertTrackAtIndex({index}, true)')
        else:
            self.add_command('reaper.InsertTrackAtIndex(reaper.CountTracks(0), true)')

        self.add_command(f'local track = reaper.GetTrack(0, {index or "reaper.CountTracks(0) - 1"})')
        self.add_command(f'reaper.GetSetMediaTrackInfo_String(track, "P_NAME", "{name}", true)')
        return self

    def set_track_volume(self, track_index: int, volume_db: float) -> "ReaScriptGenerator":
        """
        Set track volume in dB.

        Args:
            track_index: Track index (0-based)
            volume_db: Volume in dB (-inf to +12dB)

        Returns:
            Self for method chaining
        """
        # Convert dB to REAPER volume (0-4 linear scale, 1 = 0dB)
        volume_linear = 10 ** (volume_db / 20)
        self.add_comment(f"Set track {track_index} volume to {volume_db} dB")
        self.add_command(f'local track = reaper.GetTrack(0, {track_index})')
        self.add_command(f'reaper.SetMediaTrackInfo_Value(track, "D_VOL", {volume_linear})')
        return self

    def set_track_pan(self, track_index: int, pan: float) -> "ReaScriptGenerator":
        """
        Set track pan (-1.0 = full left, 0.0 = center, 1.0 = full right).

        Args:
            track_index: Track index (0-based)
            pan: Pan position (-1.0 to 1.0)

        Returns:
            Self for method chaining
        """
        self.add_comment(f"Set track {track_index} pan to {pan}")
        self.add_command(f'local track = reaper.GetTrack(0, {track_index})')
        self.add_command(f'reaper.SetMediaTrackInfo_Value(track, "D_PAN", {pan})')
        return self

    def insert_midi_item(
        self,
        track_index: int,
        start_time: float,
        length: float,
        notes: List[Dict[str, Any]],
    ) -> "ReaScriptGenerator":
        """
        Insert a MIDI item with notes.

        Args:
            track_index: Track index (0-based)
            start_time: Start position in seconds
            length: Item length in seconds
            notes: List of note dicts: {"pitch": int, "start": float, "length": float, "velocity": int}

        Returns:
            Self for method chaining
        """
        self.add_comment(f"Insert MIDI item on track {track_index}")
        self.add_command(f'local track = reaper.GetTrack(0, {track_index})')
        self.add_command(f'local item = reaper.CreateNewMIDIItemInProj(track, {start_time}, {start_time + length})')
        self.add_command('local take = reaper.GetActiveTake(item)')

        for note in notes:
            pitch = note.get("pitch", 60)
            note_start = note.get("start", 0.0)
            note_length = note.get("length", 1.0)
            velocity = note.get("velocity", 100)

            # Convert to REAPER PPQ
            self.add_command(
                f'reaper.MIDI_InsertNote(take, false, false, '
                f'{note_start * 960}, {note_length * 960}, 0, {pitch}, {velocity}, false)'
            )

        self.add_command('reaper.MIDI_Sort(take)')
        return self

    def render_project(
        self, output_path: str, format: str = "wav"
    ) -> "ReaScriptGenerator":
        """
        Render the current project.

        Args:
            output_path: Output file path
            format: Output format ("wav", "mp3", "flac")

        Returns:
            Self for method chaining
        """
        self.add_comment(f"Render project to {output_path}")
        self.add_command(f'reaper.GetSetProjectInfo_String(0, "RENDER_FILE", "{output_path}", true)')
        self.add_command('reaper.Main_OnCommand(42230, 0)  -- Render to file')
        return self

    def generate(self) -> str:
        """
        Generate final ReaScript (Lua) code.

        Returns:
            Complete Lua script as string
        """
        header = [
            "-- Generated ReaScript",
            "-- Created by reaper-bridge",
            "",
        ]
        return "\n".join(header + self.commands)

    def save(self, filepath: str) -> None:
        """
        Save generated script to file.

        Args:
            filepath: Output .lua file path
        """
        script = self.generate()
        Path(filepath).write_text(script, encoding="utf-8")


def generate_reascript() -> ReaScriptGenerator:
    """
    Convenience function to create a new ReaScript generator.

    Returns:
        New ReaScriptGenerator instance
    """
    return ReaScriptGenerator()
