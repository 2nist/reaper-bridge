# Lua Panel Examples for REAPER Integration

This document provides example Lua scripts for creating interactive panels in REAPER, demonstrating both ReaImGui (modern) and GFX (legacy) approaches for building custom UIs.

## Overview

REAPER supports two main UI systems for custom panels:

1. **ReaImGui** — Modern, GPU-accelerated immediate-mode GUI (recommended)
2. **GFX** — Legacy graphics system for simple custom UIs

Both approaches allow you to create interactive panels that integrate with REAPER's workflow, display data, and trigger automation actions.

---

## Example 1: Chord Dataset Browser (ReaImGui)

### Purpose
Browse paginated chord progression data (e.g., 1.2M progressions from E-GMD dataset) directly within REAPER.

### Features
- **Pagination controls** (Prev/Next buttons)
- **Configurable items per page** (default: 10)
- **Dynamic page range display**
- **Loads external data** from `chord_dataset_index.lua`

### Code

See [examples/chord_dataset_browser.lua](../examples/chord_dataset_browser.lua) for full implementation.

### Key Concepts

#### 1. Loading External Data

```lua
local script_path = debug.getinfo(1, "S").source:sub(2):match("(.+[/\\])") or ""
local index_file = script_path .. "chord_dataset_index.lua"
CHORD_INDEX = CHORD_INDEX or {}
local ok, err = pcall(dofile, index_file)
```

**Explanation:**
- Gets script directory path using `debug.getinfo()`
- Loads external Lua file with chord progression data
- Uses `pcall()` for safe error handling

#### 2. Creating ImGui Context

```lua
local ctx = reaper.ImGui_CreateContext("Chord Dataset Browser")
```

**Explanation:**
- Creates unique ImGui context with window title
- Required for all ReaImGui operations
- Must be destroyed on close: `reaper.ImGui_DestroyContext(ctx)`

#### 3. Pagination Logic

```lua
local page = 1
local items_per_page = 10
local total = #CHORD_INDEX
local total_pages = math.ceil(total / items_per_page)
local start_idx = (page - 1) * items_per_page + 1
local end_idx = math.min(total, page * items_per_page)
```

**Explanation:**
- Zero-indexed page system (Lua uses 1-based indexing)
- Calculate start/end indices for current page
- `math.ceil()` handles partial pages

#### 4. Drawing UI Elements

```lua
function draw()
  local visible, open = reaper.ImGui_Begin(ctx, "Chord Dataset Browser", true)
  if visible then
    reaper.ImGui_Text(ctx, string.format("Page %d / %d", page, total_pages))
    
    if reaper.ImGui_Button(ctx, "Prev") then
      if page > 1 then page = page - 1 end
    end
    
    reaper.ImGui_SameLine(ctx)
    if reaper.ImGui_Button(ctx, "Next") then
      if page < total_pages then page = page + 1 end
    end
    
    -- Display entries
    for i = start_idx, end_idx do
      local entry = CHORD_INDEX[i]
      reaper.ImGui_Text(ctx, string.format("%3d: %s", entry.id, table.concat(entry.chords, " ")))
    end
    
    reaper.ImGui_End(ctx)
  end
  
  if open then
    reaper.defer(draw)
  else
    reaper.ImGui_DestroyContext(ctx)
  end
end
```

**Key Functions:**
- `ImGui_Begin()` — Creates window, returns visibility and open state
- `ImGui_Text()` — Displays text label
- `ImGui_Button()` — Creates button, returns true when clicked
- `ImGui_SameLine()` — Places next widget on same line
- `ImGui_InputInt()` — Integer input field
- `ImGui_End()` — Ends window definition
- `reaper.defer()` — Schedules next frame draw (60 FPS loop)

### Usage

1. **Generate chord index file:**
   ```python
   from reaper_bridge import export_lua_index
   progressions = [...] # Load your progression data
   lua_code = export_lua_index(progressions)
   with open('chord_dataset_index.lua', 'w') as f:
       f.write(lua_code)
   ```

2. **Place files in REAPER Scripts folder:**
   - `chord_dataset_browser.lua`
   - `chord_dataset_index.lua` (generated)

3. **Run in REAPER:**
   - Actions → Show action list
   - New action → Load ReaScript
   - Select `chord_dataset_browser.lua`
   - Run action or assign keyboard shortcut

---

## Example 2: Chord Progression Panel (GFX)

### Purpose
Demonstrates legacy GFX system for building custom REAPER panels (stub implementation with TODOs).

### Features
- **GFX window creation** with custom dimensions
- **Basic drawing** (rectangles, text)
- **Event loop** for user interaction

### Code

See [examples/chord_progression_panel.luapanel](../examples/chord_progression_panel.luapanel) for full implementation.

### Key Concepts

#### 1. Initializing GFX Window

```lua
gfx.init("MIDI Chord Progression", 400, 300, 0, 100, 100)
```

**Parameters:**
1. Window title: `"MIDI Chord Progression"`
2. Width: `400` pixels
3. Height: `300` pixels
4. Dock state: `0` (floating window)
5. X position: `100` pixels
6. Y position: `100` pixels

#### 2. Drawing Functions

```lua
function draw()
    -- Set color: R, G, B, A (0.0-1.0)
    gfx.set(1, 1, 1, 1) -- White
    gfx.rect(0, 0, gfx.w, gfx.h, 1) -- Fill rectangle
    
    gfx.set(0, 0, 0, 1) -- Black
    gfx.x, gfx.y = 10, 20 -- Set text position
    gfx.drawstr("MIDI Chord Progression Panel")
end
```

**GFX Drawing Functions:**
- `gfx.set(r, g, b, a)` — Set drawing color (0.0-1.0)
- `gfx.rect(x, y, w, h, filled)` — Draw rectangle
- `gfx.drawstr(text)` — Draw text at (gfx.x, gfx.y)
- `gfx.w`, `gfx.h` — Current window dimensions

#### 3. Event Loop

```lua
function main()
    gfx.init("MIDI Chord Progression", 400, 300, 0, 100, 100)
    
    while gfx.getchar() >= 0 do
        draw()
        gfx.update()
    end
    
    gfx.quit()
end
```

**Explanation:**
- `gfx.getchar()` — Returns -1 when user closes window
- Loop continues until window closed
- `gfx.update()` — Refreshes display
- `gfx.quit()` — Cleans up GFX resources

### TODO Implementation Ideas

This panel is a stub with potential enhancements:

```lua
-- TODO: Load MIDI file
function load_midi()
    local filename = reaper.GetUserFileNameForRead("", "Load MIDI File", ".mid")
    if filename then
        -- Parse MIDI, extract chords, display results
    end
end

-- TODO: Extract chords from selected MIDI item
function extract_from_item()
    local item = reaper.GetSelectedMediaItem(0, 0)
    if item then
        local take = reaper.GetActiveTake(item)
        -- Extract MIDI notes, analyze chords
    end
end

-- TODO: Display chord progression as text list
function display_chords(chords)
    for i, chord in ipairs(chords) do
        gfx.x, gfx.y = 10, 40 + (i * 20)
        gfx.drawstr(string.format("%d. %s", i, chord))
    end
end
```

---

## Comparison: ReaImGui vs GFX

| Feature | ReaImGui | GFX |
|---------|----------|-----|
| **Ease of Use** | High — Widget-based API | Low — Manual drawing |
| **Performance** | GPU-accelerated | CPU-based |
| **UI Components** | Buttons, sliders, inputs, tables, etc. | Manual implementation required |
| **Modern Look** | Yes (ImGui standard) | No (retro, flat) |
| **Learning Curve** | Moderate | Steep |
| **Best For** | Complex UIs, data browsing, controls | Simple displays, custom graphics |
| **Recommended** | ✅ Yes (new projects) | ⚠️ Legacy support only |

---

## ReaImGui API Quick Reference

### Window Management
```lua
ctx = reaper.ImGui_CreateContext("Window Title")
visible, open = reaper.ImGui_Begin(ctx, "Window", true)
reaper.ImGui_End(ctx)
reaper.ImGui_DestroyContext(ctx)
```

### Widgets
```lua
reaper.ImGui_Text(ctx, "Label")
clicked = reaper.ImGui_Button(ctx, "Button Text")
changed, value = reaper.ImGui_InputInt(ctx, "##id", current_value, step)
changed, value = reaper.ImGui_SliderFloat(ctx, "Label", current, min, max)
reaper.ImGui_Checkbox(ctx, "Label", current_state)
```

### Layout
```lua
reaper.ImGui_SameLine(ctx)
reaper.ImGui_Separator(ctx)
reaper.ImGui_Spacing(ctx)
reaper.ImGui_Indent(ctx, width)
reaper.ImGui_Unindent(ctx, width)
```

### Styling
```lua
reaper.ImGui_PushStyleColor(ctx, reaper.ImGui_Col_Button(), color)
reaper.ImGui_PopStyleColor(ctx)
```

---

## Integration with reaper-bridge

### From Python to Lua

```python
from reaper_bridge import ReaperConnection

# Initialize connection
conn = ReaperConnection()

# Generate Lua panel script
lua_script = conn.generate_panel_script(
    panel_type="chord_browser",
    data_file="chord_dataset_index.lua"
)

# Write to REAPER Scripts folder
with open(conn.get_scripts_folder() + "\\my_panel.lua", "w") as f:
    f.write(lua_script)

# Trigger REAPER to run the script
conn.run_script("my_panel.lua")
```

### From Lua to Python (OSC)

```lua
-- Send message to Python listener
reaper.SendOSC("/reaper/chord_selected", {chord_id = 42})
```

```python
from reaper_bridge import OSCListener

def on_chord_selected(address, chord_id):
    print(f"User selected chord ID: {chord_id}")
    # Trigger Python automation

listener = OSCListener(handlers={
    "/reaper/chord_selected": on_chord_selected
})
listener.start()
```

---

## Additional Resources

- **REAPER ReaScript Documentation:** https://www.reaper.fm/sdk/reascript/reascript.php
- **ReaImGui API Reference:** https://github.com/cfillion/reaimgui/blob/master/API.md
- **REAPER Forum (ReaScript):** https://forum.cockos.com/forumdisplay.php?f=9
- **Lua 5.4 Reference:** https://www.lua.org/manual/5.4/

---

## See Also

- [THEME_SYSTEM.md](./THEME_SYSTEM.md) — REAPER color theme customization
- [examples/chord_dataset_browser.lua](../examples/chord_dataset_browser.lua) — Full ReaImGui implementation
- [examples/chord_progression_panel.luapanel](../examples/chord_progression_panel.luapanel) — GFX stub
- [README.md](../README.md) — Main reaper-bridge documentation
