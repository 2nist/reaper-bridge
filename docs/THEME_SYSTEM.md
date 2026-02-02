# REAPER Theme System Documentation

REAPER's theme system allows you to customize the appearance of the DAW and custom ReaImGui panels. This document covers the color format, theme structure, and how to create and apply custom themes.

## Color Format

REAPER themes use **hexadecimal color values** in the format:

```
0xRRGGBBAA
```

### Components

| Component | Position | Range | Description |
|-----------|----------|-------|-------------|
| **RR** | Bytes 1-2 | 00-FF | Red channel (0-255) |
| **GG** | Bytes 3-4 | 00-FF | Green channel (0-255) |
| **BB** | Bytes 5-6 | 00-FF | Blue channel (0-255) |
| **AA** | Bytes 7-8 | 00-FF | Alpha/transparency (FF = opaque) |

### Examples

| Color | Hex Value | RGB Equivalent |
|-------|-----------|----------------|
| Pure Red | `0xFF0000FF` | RGB(255, 0, 0) |
| Pure Green | `0x00FF00FF` | RGB(0, 255, 0) |
| Pure Blue | `0x0000FFFF` | RGB(0, 0, 255) |
| Black | `0x000000FF` | RGB(0, 0, 0) |
| White | `0xFFFFFFFF` | RGB(255, 255, 255) |
| Gray 50% | `0x808080FF` | RGB(128, 128, 128) |
| Orange | `0xFF8000FF` | RGB(255, 128, 0) |
| Magenta | `0xFF00FFFF` | RGB(255, 0, 255) |
| Cyan | `0x00FFFFFF` | RGB(0, 255, 255) |
| Yellow | `0xFFFF00FF` | RGB(255, 255, 0) |

### Converting RGB to Hex

**Formula:**
```
RGB(r, g, b) → 0xRRGGBBFF
```

**Example:** RGB(218, 112, 214) → Orchid color
```
R = 218 = 0xDA
G = 112 = 0x70
B = 214 = 0xD6
Result: 0xDA70D6FF
```

**Quick conversion in Python:**
```python
def rgb_to_hex(r, g, b, a=255):
    return f"0x{r:02X}{g:02X}{b:02X}{a:02X}"

print(rgb_to_hex(218, 112, 214))  # 0xDA70D6FF
```

---

## Theme Structure

A REAPER theme defines colors for various UI elements. Here's the basic structure:

```lua
local custom_theme = {
    -- Window background
    background = 0x2B2B2BFF,     -- Dark gray
    
    -- Text color
    text = 0xFFFFFFFF,           -- Pure white
    
    -- Button colors (3 states)
    button = 0x404040FF,         -- Default state
    button_hovered = 0x505050FF, -- Mouse hover
    button_active = 0x606060FF,  -- Click/active state
}
```

### Core Theme Properties

| Property | Description | Typical Values |
|----------|-------------|----------------|
| `background` | Window/panel background | Dark: 0x1E1E1EFF, Light: 0xF0F0F0FF |
| `text` | Primary text color | Dark theme: 0xFFFFFFFF, Light: 0x000000FF |
| `button` | Button default state | Medium gray: 0x404040FF |
| `button_hovered` | Button hover state | Lighter than default: 0x505050FF |
| `button_active` | Button pressed state | Even lighter: 0x606060FF |

### Extended Properties (Optional)

```lua
local extended_theme = {
    -- Core properties
    background = 0x2B2B2BFF,
    text = 0xFFFFFFFF,
    button = 0x404040FF,
    button_hovered = 0x505050FF,
    button_active = 0x606060FF,
    
    -- Extended properties
    border = 0x1A1A1AFF,         -- Window borders
    header = 0x353535FF,         -- Header backgrounds
    slider = 0x4A90E2FF,         -- Slider track
    slider_grab = 0x5FA3F0FF,    -- Slider handle
    input_bg = 0x303030FF,       -- Input field background
    input_border = 0x484848FF,   -- Input field border
    accent = 0x0078D7FF,         -- Accent color (focus, selection)
}
```

---

## Built-in Theme Examples

### 1. Default Dark Theme

```lua
local default_dark = {
    background = 0x2B2B2BFF,     -- Dark gray
    text = 0xFFFFFFFF,           -- White
    button = 0x404040FF,         -- Medium gray
    button_hovered = 0x505050FF, -- Lighter gray
    button_active = 0x606060FF,  -- Even lighter
}
```

**Use case:** General-purpose, low eye strain for extended sessions

---

### 2. Warm Orange Theme

```lua
local warm_theme = {
    background = 0x2D1B14FF,     -- Dark brown
    text = 0xFFF8F0FF,           -- Warm white
    button = 0xD2691EFF,         -- Chocolate orange
    button_hovered = 0xFF7F00FF, -- Bright orange
    button_active = 0xB8860BFF,  -- Dark golden rod
}
```

**Use case:** Cozy, creative environments; music production at night

---

### 3. Cool Teal Theme

```lua
local cool_theme = {
    background = 0x0D1B2AFF,     -- Dark navy
    text = 0xF0FDFFFF,           -- Cool white
    button = 0x1B4B6BFF,         -- Steel blue
    button_hovered = 0x2E86ABFF, -- Light blue
    button_active = 0x0F3460FF,  -- Dark blue
}
```

**Use case:** Calm, focused work; reduces visual fatigue

---

### 4. High Contrast Theme

```lua
local contrast_theme = {
    background = 0x000000FF,     -- Pure black
    text = 0xFFFFFFFF,           -- Pure white
    button = 0x333333FF,         -- Dark gray
    button_hovered = 0x666666FF, -- Medium gray
    button_active = 0x999999FF,  -- Light gray
}
```

**Use case:** Accessibility, bright environments, presentations

---

### 5. Pastel Theme

```lua
local pastel_theme = {
    background = 0xFFF5EEFF,     -- Soft peach
    text = 0x4A4A4AFF,           -- Dark gray (readable on light)
    button = 0xFFB6C1FF,         -- Light pink
    button_hovered = 0xFF96AFFF, -- Darker pink
    button_active = 0xFF7FA3FF,  -- Even darker pink
}
```

**Use case:** Bright studios, daytime work, cheerful aesthetic

---

### 6. Neon/Cyberpunk Theme

```lua
local neon_theme = {
    background = 0x0A0A0AFF,     -- Near black
    text = 0x00FF00FF,           -- Bright green
    button = 0xFF00FFFF,         -- Magenta
    button_hovered = 0xFF33FFFF, -- Lighter magenta
    button_active = 0xFF66FFFF,  -- Even lighter magenta
}
```

**Use case:** DJ performances, VJ setups, high-energy environments

---

## Creating Custom Themes

### Step 1: Choose a Color Palette

Use online tools to find colors:
- **HTML Color Codes:** https://htmlcolorcodes.com/color-picker/
- **Coolors.co:** https://coolors.co/ (palette generator)
- **Adobe Color:** https://color.adobe.com/

### Step 2: Define Your Theme

```lua
local my_theme = {
    background = 0x______FF,  -- Replace with your background color
    text = 0x______FF,        -- Replace with your text color
    button = 0x______FF,      -- Replace with button color
    button_hovered = 0x______FF,
    button_active = 0x______FF,
}
```

### Step 3: Test Color Harmony

Ensure good contrast ratios:
- **Text vs Background:** At least 4.5:1 ratio (WCAG AA standard)
- **Button States:** Clearly distinguishable (10-15% lighter for hover)

**Check contrast:** https://webaim.org/resources/contrastchecker/

### Step 4: Apply Your Theme

#### Method A: Code Integration

Copy your theme table into your ReaScript:

```lua
-- In your ReaImGui script
local my_theme = {
    background = 0x1E1E2EFF,
    text = 0xE0E0E0FF,
    button = 0x5E5EAAFF,
    button_hovered = 0x7E7ECCFF,
    button_active = 0x9E9EEEFF,
}

-- Apply colors
reaper.ImGui_PushStyleColor(ctx, reaper.ImGui_Col_WindowBg(), my_theme.background)
reaper.ImGui_PushStyleColor(ctx, reaper.ImGui_Col_Text(), my_theme.text)
reaper.ImGui_PushStyleColor(ctx, reaper.ImGui_Col_Button(), my_theme.button)
reaper.ImGui_PushStyleColor(ctx, reaper.ImGui_Col_ButtonHovered(), my_theme.button_hovered)
reaper.ImGui_PushStyleColor(ctx, reaper.ImGui_Col_ButtonActive(), my_theme.button_active)

-- Draw your UI
-- ...

-- Pop colors when done
reaper.ImGui_PopStyleColor(ctx, 5) -- Pop 5 colors
```

#### Method B: Theme Switcher

Create a theme manager:

```lua
local themes = {
    dark = {
        background = 0x2B2B2BFF,
        text = 0xFFFFFFFF,
        button = 0x404040FF,
        button_hovered = 0x505050FF,
        button_active = 0x606060FF,
    },
    warm = {
        background = 0x2D1B14FF,
        text = 0xFFF8F0FF,
        button = 0xD2691EFF,
        button_hovered = 0xFF7F00FF,
        button_active = 0xB8860BFF,
    },
}

local current_theme = "dark"

function apply_theme(theme_name)
    local theme = themes[theme_name]
    reaper.ImGui_PushStyleColor(ctx, reaper.ImGui_Col_WindowBg(), theme.background)
    reaper.ImGui_PushStyleColor(ctx, reaper.ImGui_Col_Text(), theme.text)
    reaper.ImGui_PushStyleColor(ctx, reaper.ImGui_Col_Button(), theme.button)
    reaper.ImGui_PushStyleColor(ctx, reaper.ImGui_Col_ButtonHovered(), theme.button_hovered)
    reaper.ImGui_PushStyleColor(ctx, reaper.ImGui_Col_ButtonActive(), theme.button_active)
end

function draw()
    apply_theme(current_theme)
    
    -- UI with theme switcher
    if reaper.ImGui_Button(ctx, "Dark Theme") then
        reaper.ImGui_PopStyleColor(ctx, 5)
        current_theme = "dark"
    end
    reaper.ImGui_SameLine(ctx)
    if reaper.ImGui_Button(ctx, "Warm Theme") then
        reaper.ImGui_PopStyleColor(ctx, 5)
        current_theme = "warm"
    end
    
    -- Rest of UI...
    
    reaper.ImGui_PopStyleColor(ctx, 5)
end
```

---

## ReaImGui Color Constants

Common `ImGui_Col_*` constants for styling:

| Constant | Description |
|----------|-------------|
| `ImGui_Col_WindowBg()` | Window background |
| `ImGui_Col_Text()` | Primary text |
| `ImGui_Col_Button()` | Button default |
| `ImGui_Col_ButtonHovered()` | Button hover |
| `ImGui_Col_ButtonActive()` | Button active/pressed |
| `ImGui_Col_Border()` | Window borders |
| `ImGui_Col_FrameBg()` | Input field backgrounds |
| `ImGui_Col_Header()` | Header backgrounds |
| `ImGui_Col_HeaderHovered()` | Header hover |
| `ImGui_Col_SliderGrab()` | Slider handle |
| `ImGui_Col_TitleBg()` | Title bar |

**Complete list:** https://github.com/cfillion/reaimgui/blob/master/API.md#colors

---

## Best Practices

### 1. Maintain Readability
- **Contrast ratio:** Minimum 4.5:1 for text
- **Button states:** Make hover/active states obvious
- **Consistent brightness:** Keep similar elements at similar brightness levels

### 2. Use Color Psychology
- **Blue/Cyan:** Calm, technical, professional
- **Orange/Warm:** Creative, energetic, inviting
- **Green:** Natural, balanced, productive
- **Red:** Alert, urgent, error (use sparingly)
- **Purple/Magenta:** Creative, artistic, premium

### 3. Test in Real Conditions
- Test under different lighting (bright studio vs dark room)
- Check on different monitors (some have poor color accuracy)
- Try extended use (3-4 hours) to ensure no eye strain

### 4. Provide Theme Presets
Always include at least:
- **Dark theme:** Low eye strain
- **Light theme:** Bright environments
- **High contrast:** Accessibility

---

## Integration with reaper-bridge

### Applying Themes from Python

```python
from reaper_bridge import ReaperConnection

conn = ReaperConnection()

# Define theme in Python
warm_theme = {
    "background": 0x2D1B14FF,
    "text": 0xFFF8F0FF,
    "button": 0xD2691EFF,
    "button_hovered": 0xFF7F00FF,
    "button_active": 0xB8860BFF,
}

# Generate Lua code to apply theme
lua_code = conn.generate_theme_code(warm_theme)

# Execute in REAPER
conn.execute_lua(lua_code)
```

---

## Additional Resources

- **ReaImGui API:** https://github.com/cfillion/reaimgui/blob/master/API.md
- **Color Contrast Checker:** https://webaim.org/resources/contrastchecker/
- **Color Palette Generator:** https://coolors.co/
- **Material Design Colors:** https://materialui.co/colors

---

## See Also

- [LUA_EXAMPLES.md](./LUA_EXAMPLES.md) — Lua panel implementation examples
- [examples/custom_theme_template.lua](../examples/custom_theme_template.lua) — Full theme template
- [README.md](../README.md) — Main reaper-bridge documentation
