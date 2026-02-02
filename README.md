# reaper-bridge

Python-to-REAPER automation bridge with ReaScript generation and OSC support.

## Features

- **ReaScript Generation**: Generate Lua scripts for REAPER programmatically from Python
- **OSC Control**: Real-time REAPER automation via OSC
- **High-Level API**: Pythonic track objects with method chaining
- **MIDI Support**: Create MIDI items and insert notes programmatically
- **Max for Live Integration**: Designed for use with PowerTrioArranger and PT4EGMDM4L

## Installation

```bash
pip install reaper-bridge
```

## Quick Start

### Generate a ReaScript (Lua)

```python
from reaper_bridge import generate_reascript

# Create script generator
script = generate_reascript()

# Add tracks and configuration
script.create_track("Bass", index=0)
script.set_track_volume(0, -6.0)  # -6 dB
script.set_track_pan(0, -0.1)     # Slightly left

# Add MIDI notes
bass_notes = [
    {"pitch": 36, "start": 0.0, "length": 1.0, "velocity": 100},
    {"pitch": 43, "start": 1.0, "length": 1.0, "velocity": 90},
]
script.insert_midi_item(track_index=0, start_time=0.0, length=2.0, notes=bass_notes)

# Save script
script.save("my_reascript.lua")
```

### Real-Time OSC Control

```python
from reaper_bridge import ReaperOSC

# Connect to REAPER (OSC must be enabled in REAPER preferences)
osc = ReaperOSC()

# Control tracks
osc.set_track_volume(track_number=1, volume=0.8)
osc.set_track_pan(track_number=1, pan=0.0)
osc.set_track_mute(track_number=2, mute=True)

# Control playback
osc.play()
osc.set_tempo(120.0)
```

### High-Level Track API

```python
from reaper_bridge import TrackCollection, ReaperOSC

# Create track collection with OSC control
osc = ReaperOSC()
tracks = TrackCollection(osc_client=osc)

# Add and configure tracks with method chaining
bass = tracks.add_track("Bass")
bass.set_volume(0.8).set_pan(-0.2).unmute()

drums = tracks.add_track("Drums")
drums.set_volume(0.9).set_pan(0.2).solo()

# Batch operations
tracks.reset_all_volumes(0.8)
tracks.mute_all()
```

## API Reference

### ReaScriptGenerator

Generate Lua scripts for REAPER automation.

**Methods:**
- `create_track(name, index=None)` - Create a new track
- `set_track_volume(track_index, volume_db)` - Set volume in dB
- `set_track_pan(track_index, pan)` - Set pan (-1.0 to 1.0)
- `insert_midi_item(track_index, start_time, length, notes)` - Insert MIDI item
- `render_project(output_path, format="wav")` - Render project
- `add_command(lua_code)` - Add raw Lua code
- `add_comment(comment)` - Add Lua comment
- `generate()` - Generate final script as string
- `save(filepath)` - Save script to .lua file

**Example:**
```python
script = generate_reascript()
script.create_track("Piano", 0)
script.set_track_volume(0, -3.0)
script.save("piano_setup.lua")
```

### ReaperOSC

Real-time REAPER control via OSC.

**Methods:**
- `set_track_volume(track_number, volume)` - Volume (0.0-1.0)
- `set_track_pan(track_number, pan)` - Pan (-1.0 to 1.0)
- `set_track_mute(track_number, mute)` - Mute/unmute
- `set_track_solo(track_number, solo)` - Solo/unsolo
- `set_track_name(track_number, name)` - Set track name
- `play()` - Start playback
- `stop()` - Stop playback
- `record()` - Start recording
- `set_tempo(bpm)` - Set project tempo
- `set_time_signature(numerator, denominator)` - Set time signature

**Example:**
```python
osc = ReaperOSC()
osc.set_track_volume(1, 0.8)
osc.play()
```

### Track & TrackCollection

High-level track objects with state management.

**Track Methods:**
- `set_volume(volume)` - Set volume (0.0-1.0)
- `set_pan(pan)` - Set pan (-1.0 to 1.0)
- `mute() / unmute()` - Mute control
- `solo() / unsolo()` - Solo control
- `set_name(name)` - Set track name
- `to_dict()` - Export state as dictionary

**TrackCollection Methods:**
- `add_track(name)` - Add new track
- `get_track(track_number)` - Get track by number (1-based)
- `mute_all() / unmute_all()` - Batch mute control
- `reset_all_volumes(volume)` - Reset all volumes
- `to_dict()` - Export all tracks as list

**Example:**
```python
tracks = TrackCollection(osc_client=osc)
bass = tracks.add_track("Bass")
bass.set_volume(0.8).set_pan(-0.2)
```

## REAPER OSC Setup

1. Open REAPER Preferences: `Options > Preferences` (Ctrl+P)
2. Navigate to: `Control/OSC/web`
3. Click `Add` to create new OSC device
4. Configure:
   - Mode: `OSC (Open Sound Control)`
   - Local listen port: `9000` (default)
   - Device name: `Python Bridge`
5. Click `OK` to save

The default OSC connection uses `127.0.0.1:9000`. Change with:

```python
from reaper_bridge import OSCConnection, ReaperOSC

connection = OSCConnection(host="127.0.0.1", port=8000)
osc = ReaperOSC(connection)
```

## Use Cases

### Music Production
- Automate track setup and configuration
- Generate MIDI patterns programmatically
- Batch process track settings

### Max for Live Integration
- Generate ReaScripts from Max patches
- Real-time REAPER control from Max/MSP
- Bridge between Max and REAPER workflows

### Live Performance
- Dynamic track control based on performance data
- Automated mixing adjustments
- MIDI-driven REAPER automation

### Composition Tools
- Algorithmic track generation
- Template creation from Python
- MIDI pattern libraries

## Integration with PowerTrioArranger

```python
# In Max for Live (Node.js context)
const { execSync } = require('child_process');

// Generate REAPER tracks from Max
const generateTracks = (chordProgression) => {
    const pythonCode = `
from reaper_bridge import generate_reascript

script = generate_reascript()
for i, chord in enumerate(${JSON.stringify(chordProgression)}):
    script.create_track(f"Chord {i}: {chord}", i)
    script.set_track_volume(i, -6.0)

script.save('arrangement.lua')
    `;
    
    execSync(`python -c "${pythonCode}"`);
};

// Use OSC for real-time control
const controlReaper = (trackNum, volume) => {
    const oscCode = `
from reaper_bridge import ReaperOSC
osc = ReaperOSC()
osc.set_track_volume(${trackNum}, ${volume})
    `;
    
    execSync(`python -c "${oscCode}"`);
};
```

## Related Projects

- [python-midi-toolkit](https://github.com/2nist/python-midi-toolkit) - MIDI processing and analysis
- [PowerTrioArranger](https://github.com/2nist/PowerTrioArranger) - Max for Live chord arranging tool
- [PT4EGMDM4L](https://github.com/2nist/PT4EGMDM4L) - Advanced Max for Live composition tools

## Requirements

- Python 3.7+
- python-osc >= 1.8.0
- REAPER (for live OSC control)

## License

MIT License - see LICENSE file for details

## Contributing

Contributions welcome! This library is extracted from the python-midi-toolkit and reaper_toolkit projects as part of a code modularization effort.

## Author

2nist - https://github.com/2nist
