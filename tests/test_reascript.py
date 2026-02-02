"""
Tests for reaper-bridge ReaScript generation.
"""

from reaper_bridge import ReaScriptGenerator, generate_reascript


def test_basic_script_generation():
    """Test basic ReaScript generation."""
    script = ReaScriptGenerator()
    script.add_comment("Test script")
    script.add_command('reaper.ShowConsoleMsg("Hello from Python!")')

    output = script.generate()
    assert "-- Test script" in output
    assert 'reaper.ShowConsoleMsg("Hello from Python!")' in output


def test_create_track():
    """Test track creation script."""
    script = generate_reascript()
    script.create_track("Bass", index=0)

    output = script.generate()
    assert "Create track: Bass" in output
    assert "InsertTrackAtIndex" in output
    assert 'P_NAME", "Bass"' in output


def test_set_track_volume():
    """Test track volume setting."""
    script = generate_reascript()
    script.set_track_volume(track_index=0, volume_db=-6.0)

    output = script.generate()
    assert "Set track 0 volume to -6.0 dB" in output
    assert "D_VOL" in output


def test_set_track_pan():
    """Test track pan setting."""
    script = generate_reascript()
    script.set_track_pan(track_index=0, pan=0.5)

    output = script.generate()
    assert "Set track 0 pan to 0.5" in output
    assert "D_PAN" in output


def test_insert_midi_item():
    """Test MIDI item insertion."""
    script = generate_reascript()
    notes = [
        {"pitch": 60, "start": 0.0, "length": 1.0, "velocity": 100},
        {"pitch": 64, "start": 1.0, "length": 1.0, "velocity": 100},
        {"pitch": 67, "start": 2.0, "length": 1.0, "velocity": 100},
    ]
    script.insert_midi_item(track_index=0, start_time=0.0, length=4.0, notes=notes)

    output = script.generate()
    assert "Insert MIDI item on track 0" in output
    assert "CreateNewMIDIItemInProj" in output
    assert "MIDI_InsertNote" in output
    assert "MIDI_Sort" in output


def test_render_project():
    """Test project rendering script."""
    script = generate_reascript()
    script.render_project(output_path="C:/output.wav", format="wav")

    output = script.generate()
    assert "Render project to C:/output.wav" in output
    assert "RENDER_FILE" in output


def test_indentation():
    """Test code indentation."""
    script = generate_reascript()
    script.add_command("if true then")
    script.indent()
    script.add_command('reaper.ShowConsoleMsg("Inside if")')
    script.dedent()
    script.add_command("end")

    output = script.generate()
    lines = output.split("\n")
    # Find the lines we added
    if_line = next(l for l in lines if "if true then" in l)
    msg_line = next(l for l in lines if "Inside if" in l)
    end_line = next(l for l in lines if l.strip() == "end")

    # Check that the message is indented more than the if/end
    assert msg_line.startswith("  ")


def test_method_chaining():
    """Test method chaining API."""
    script = (
        generate_reascript()
        .add_comment("Chained commands")
        .create_track("Drums", 0)
        .set_track_volume(0, -3.0)
        .set_track_pan(0, -0.2)
    )

    output = script.generate()
    assert "Chained commands" in output
    assert "Create track: Drums" in output
    assert "Set track 0 volume to -3.0 dB" in output
    assert "Set track 0 pan to -0.2" in output


def test_save_to_file(tmp_path):
    """Test saving script to file."""
    script = generate_reascript()
    script.add_comment("Test save")
    script.create_track("Test Track", 0)

    output_file = tmp_path / "test_script.lua"
    script.save(str(output_file))

    assert output_file.exists()
    content = output_file.read_text()
    assert "-- Test save" in content
    assert "Test Track" in content


if __name__ == "__main__":
    print("Running reaper-bridge tests...")
    test_basic_script_generation()
    print("✓ Basic script generation")

    test_create_track()
    print("✓ Create track")

    test_set_track_volume()
    print("✓ Set track volume")

    test_set_track_pan()
    print("✓ Set track pan")

    test_insert_midi_item()
    print("✓ Insert MIDI item")

    test_render_project()
    print("✓ Render project")

    test_indentation()
    print("✓ Indentation")

    test_method_chaining()
    print("✓ Method chaining")

    print("\n8/8 tests passed!")
