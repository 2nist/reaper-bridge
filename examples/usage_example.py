"""
Usage examples for reaper-bridge.
"""

from reaper_bridge import (
    ReaScriptGenerator,
    generate_reascript,
    ReaperOSC,
    OSCConnection,
    Track,
    TrackCollection,
)


def example_1_generate_reascript():
    """Example 1: Generate a ReaScript to create tracks with MIDI."""
    print("Example 1: Generate ReaScript")
    print("-" * 50)

    script = generate_reascript()

    # Create bass track
    script.create_track("Bass", index=0)
    script.set_track_volume(0, -6.0)  # -6 dB
    script.set_track_pan(0, -0.1)  # Slightly left

    # Create drum track
    script.create_track("Drums", index=1)
    script.set_track_volume(1, -3.0)  # -3 dB
    script.set_track_pan(1, 0.1)  # Slightly right

    # Add MIDI notes to bass track
    bass_notes = [
        {"pitch": 36, "start": 0.0, "length": 1.0, "velocity": 100},  # C1
        {"pitch": 36, "start": 1.0, "length": 1.0, "velocity": 80},
        {"pitch": 43, "start": 2.0, "length": 1.0, "velocity": 90},  # G1
        {"pitch": 36, "start": 3.0, "length": 1.0, "velocity": 100},
    ]
    script.insert_midi_item(
        track_index=0, start_time=0.0, length=4.0, notes=bass_notes
    )

    # Save script
    script.save("generated_bass_drums.lua")
    print("✓ Generated: generated_bass_drums.lua")
    print(script.generate())


def example_2_osc_control():
    """Example 2: Real-time OSC control of REAPER."""
    print("\nExample 2: OSC Control")
    print("-" * 50)

    # Connect to REAPER OSC server (must be enabled in REAPER preferences)
    osc = ReaperOSC()

    # Control track 1
    print("Setting track 1 volume to 0.8...")
    osc.set_track_volume(track_number=1, volume=0.8)

    print("Panning track 1 to center...")
    osc.set_track_pan(track_number=1, pan=0.0)

    print("Setting track name...")
    osc.set_track_name(track_number=1, name="OSC Bass")

    # Control playback
    print("Starting playback...")
    osc.play()

    print("Setting tempo to 120 BPM...")
    osc.set_tempo(120.0)


def example_3_track_objects():
    """Example 3: High-level Track objects."""
    print("\nExample 3: Track Objects")
    print("-" * 50)

    # Create track collection with OSC connection
    osc = ReaperOSC()
    tracks = TrackCollection(osc_client=osc)

    # Add tracks
    bass = tracks.add_track("Bass")
    drums = tracks.add_track("Drums")
    synth = tracks.add_track("Synth")

    # Configure tracks with method chaining
    bass.set_volume(0.8).set_pan(-0.2).set_name("Bass Track")

    drums.set_volume(0.9).set_pan(0.2).mute()

    synth.set_volume(0.7).set_pan(0.0).solo()

    # Batch operations
    print("Resetting all volumes...")
    tracks.reset_all_volumes(0.8)

    # Export state
    print("\nTrack states:")
    for track_dict in tracks.to_dict():
        print(f"  Track {track_dict['track_number']}: {track_dict['name']}")
        print(f"    Volume: {track_dict['volume']}")
        print(f"    Pan: {track_dict['pan']}")
        print(f"    Mute: {track_dict['mute']}")
        print(f"    Solo: {track_dict['solo']}")


def example_4_complex_script():
    """Example 4: Complex multi-track script generation."""
    print("\nExample 4: Complex Script")
    print("-" * 50)

    script = generate_reascript()

    # Create multiple tracks
    for i, name in enumerate(["Kick", "Snare", "Hi-Hat", "Bass"]):
        script.create_track(name, index=i)
        script.set_track_volume(i, -3.0)

        # Pan drums left/right alternating
        if i < 3:
            pan = -0.3 if i % 2 == 0 else 0.3
            script.set_track_pan(i, pan)

    # Add kick pattern
    kick_notes = [
        {"pitch": 36, "start": 0.0, "length": 0.25, "velocity": 127},
        {"pitch": 36, "start": 1.0, "length": 0.25, "velocity": 127},
        {"pitch": 36, "start": 2.0, "length": 0.25, "velocity": 127},
        {"pitch": 36, "start": 3.0, "length": 0.25, "velocity": 127},
    ]
    script.insert_midi_item(track_index=0, start_time=0.0, length=4.0, notes=kick_notes)

    print("✓ Generated complex multi-track script")
    print(f"Total lines: {len(script.generate().split(chr(10)))}")


def example_5_max_for_live_integration():
    """Example 5: Integration with Max for Live."""
    print("\nExample 5: Max for Live Integration")
    print("-" * 50)

    # This would be called from Max for Live using Node.js
    integration_code = """
    // In Max for Live (Node.js context):
    const { execSync } = require('child_process');

    // Generate ReaScript from Max
    const pythonCode = `
from reaper_bridge import generate_reascript

script = generate_reascript()
script.create_track('From Max', 0)
script.set_track_volume(0, -6.0)
script.save('max_generated.lua')
print('Script saved!')
    `;

    const result = execSync(`python -c "${pythonCode}"`).toString();
    outlet(0, result);

    // Or use OSC for real-time control:
    const oscCode = `
from reaper_bridge import ReaperOSC
osc = ReaperOSC()
osc.set_track_volume(1, 0.8)
osc.play()
    `;

    execSync(`python -c "${oscCode}"`);
    """

    print("Max for Live integration example:")
    print(integration_code)


if __name__ == "__main__":
    # Run examples
    example_1_generate_reascript()

    print("\n" + "=" * 50)
    print("NOTE: Examples 2-3 require REAPER running with OSC enabled")
    print("Enable OSC in: REAPER Preferences > Control/OSC/web")
    print("Default settings: Mode=OSC, Local port=9000")
    print("=" * 50)

    # Uncomment to run live OSC examples (requires REAPER):
    # example_2_osc_control()
    # example_3_track_objects()

    example_4_complex_script()
    example_5_max_for_live_integration()

    print("\n✓ All examples complete!")
