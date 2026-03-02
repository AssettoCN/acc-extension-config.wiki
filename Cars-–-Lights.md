Most of the time, CSP can automatically guess light parameters from `lights.ini`. But if guessing doesn't work perfectly, or you need more control, you can override all of the parameters manually. [See also](Cars-–-About-guessed-configs)

Each light type has a shared section (applied to all lights of that type at index 0) and individual sections (per-light overrides). If a parameter is not set in the individual section, the value from the shared section is used. If neither is set, the parameter is guessed or uses its default value.

### Section names

| Light type | Shared section (index 0) | Individual section |
|---|---|---|
| Headlights | `[LIGHT_HEADLIGHTS]` | `[LIGHT_HEADLIGHT_0]`, `[LIGHT_HEADLIGHT_1]`, … |
| Brake lights | `[LIGHT_BRAKES]` | `[LIGHT_BRAKE_0]`, `[LIGHT_BRAKE_1]`, … |
| Reverse lights | `[LIGHT_REVERSE]` | `[LIGHT_REVERSE_0]`, `[LIGHT_REVERSE_1]`, … |
| KERS lights | `[LIGHT_KERS]` | `[LIGHT_KERS_0]`, `[LIGHT_KERS_1]`, … |
| Open door lights | `[LIGHT_OPENDOORS]` | `[LIGHT_OPENDOORS_0]`, `[LIGHT_OPENDOORS_1]`, … |
| Turn signals (left) | `[LIGHT_TURNSIGNALS_LEFT]` | `[LIGHT_TURNSIGNAL_LEFT_0]`, `[LIGHT_TURNSIGNAL_LEFT_1]`, … |
| Turn signals (right) | `[LIGHT_TURNSIGNALS_RIGHT]` | `[LIGHT_TURNSIGNAL_RIGHT_0]`, `[LIGHT_TURNSIGNAL_RIGHT_1]`, … |
| Cornering lamps (left) | `[LIGHT_CORNERINGLAMP_LEFT]` | `[LIGHT_CORNERINGLAMP_LEFT_0]`, `[LIGHT_CORNERINGLAMP_LEFT_1]`, … |
| Cornering lamps (right) | `[LIGHT_CORNERINGLAMP_RIGHT]` | `[LIGHT_CORNERINGLAMP_RIGHT_0]`, `[LIGHT_CORNERINGLAMP_RIGHT_1]`, … |
| LED panel lights | `[LIGHT_LED_PANEL]` | `[LIGHT_LED_PANEL_0]`, `[LIGHT_LED_PANEL_1]`, … |
| Extra lights | `[LIGHT_EXTRA]` | `[LIGHT_EXTRA_0]`, `[LIGHT_EXTRA_1]`, … |
| Brake disc lights | — | `[LIGHT_BRAKEDISCS_FRONT]`, `[LIGHT_BRAKEDISCS_REAR]` (shared: `[LIGHT_BRAKEDISCS]`) |
| License plate lights | — | `[LIGHT_LICENSEPLATE]` |
| Bounced headlights | — | `[BOUNCED_HEADLIGHTS]` (shared: `[BOUNCED]`) |
| Bounced brake lights | — | `[BOUNCED_BRAKE_LIGHTS]` (shared: `[BOUNCED]`) |
| Bounced interior light | — | `[BOUNCED_INTERIOR_LIGHT]` |
| Bounced mirror light | — | `[BOUNCED_MIRROR_LIGHT]` |

Up to 4 instances of each main light type (headlights, brake lights, reverse lights, etc.) are loaded automatically.

### Common parameters (shared by all light types)

These parameters can be used in any of the light type sections listed above. Values shown are defaults; actual defaults may vary per light type (noted where applicable).

```ini
[LIGHT_HEADLIGHT_0]  ; or any other light section
; Color and appearance
COLOR = 1, 1, 1, 10            ; light color as R, G, B, brightness (fourth value is a multiplier)
OFF_COLOR = 0.5, 0.5, 0.5, 1   ; color when in "off" state (for lights like brakes with tail lights)
BASE_COLOR = 1, 1, 1, 1         ; multiplied with COLOR to produce the final color
OFF_MULT = …                    ; multiplier applied to main color to produce off color (used if OFF_COLOR is not set; default varies per type)

; Position and mirroring
POSITION = X, Y, Z              ; light position in car space
MIRROR = 0.5                    ; if set, light is mirrored to the other side of the car at this X offset
OFF_POSITION = X, Y, Z          ; position for the "off" state light
OFF_MIRROR = 0.5                ; mirror offset for the off state
OFFSET = X, Y, Z                ; additional offset added to both main and off positions
OFF_OFFSET = X, Y, Z            ; additional offset added only to off position
ONESIDED =                       ; if set, disables mirroring; use value "RIGHT" for right side only

; Direction and shape
DIRECTION = 0, -0.2, 1          ; light direction
SPOT = 48                        ; spot angle in degrees (0 for point lights)
SPOT_SHARPNESS = 0               ; 0 = brightest in the middle, 1 = bright until the edge
SPOT_EDGE = 0.04, 0.04, 0.04    ; subtle color fringing at the edge of the light cone (R, G, B offsets)
SPOT_EDGE_SHARPNESS = 30         ; sharpness of that color fringe

; Range and fading
RANGE = 240                      ; how far light reaches in meters
RAW_RANGE = 0                    ; if 1, RANGE is used as-is without nearby/distance adjustments
RANGE_GRADIENT_OFFSET = 0        ; at what fraction of range the light starts to fade (0…1)
FADE_AT = 450                    ; distance from camera at which light starts to fade (meters)
FADE_SMOOTH = 50                 ; transition distance for fading (meters)

; Off state (when light condition is not fully met, e.g. tail lights when headlights on but brakes not pressed)
OFF_RANGE_MULT = …               ; range multiplier for the off state
OFF_FADE_MULT = …                ; fade multiplier for the off state

; Specular and diffuse
SPECULAR_MULT = 1                ; specular reflection intensity
DIFFUSE_CONCENTRATION = 0.88     ; 1 = surfaces facing away are fully dark, 0 = everything is lit
SINGLE_FREQUENCY = 0             ; set to 1 for sodium-type monochromatic lights
LONG_SPECULAR = 1                ; long speculars for wet look with Rain FX

; Self-lighting
SELF_LIGHTNING = 0               ; how the light affects its own car: 0 = off, 1 = on, "EXTERIORONLY" = exterior only

; Visibility
INTERIOR_ONLY = 0                ; only visible from interior camera
EXTERIOR_ONLY = 0                ; only visible from exterior camera
AFFECTS_TRACK = 1                ; whether the light illuminates the track; set to "INTERIOR_ONLY" to skip exteriors of other cars too
DISTANT_GLARE = 1                ; draw a distant glare for this light (only for non-line, track-affecting lights)
NO_SELF_SPECULAR = 1             ; disable specular on the car itself

; Binding to emissive meshes
BOUND_TO = mesh_name1, mesh_name2  ; bind light brightness to emissive meshes (comma-separated names; use "meshname:channel" for multichannel emissives)
BOUND_EMISSIVE_MAX = 500           ; maximum emissive value used for brightness calculation (set to 0 if BOUND_VERSION > 0)
BOUND_EXP = 1                     ; exponent applied to bound emissive brightness
BOUND_VERSION = 0                  ; version of bound calculation (version 1 uses different defaults)
EMISSIVE_INDEX = …                 ; for extended light types, manually specify which emissive to bind to

; Fake shadow and ambient
FADE_FAKE_SHADOW = 0              ; reduce fake shadow intensity when light is active (0…1)
AMBIENT_INFLUENCE = 1             ; how much day/night affects the light brightness (0…1)

; Disable conditions
DISABLE_WITH_BOUNCED_LIGHT = 0   ; disable when Extra FX bounced light is active
DISABLE_WITH_EMISSIVE_LIGHT = 0  ; disable when Extra FX emissive light is active

; Relative positioning
RELATIVE_TO = node_name           ; attach light to a specific node (useful for moving parts like popup headlights)

; Line lights (overrides position/direction for a line light shape)
LINE_FROM = X, Y, Z               ; start point of a line light
LINE_TO = X, Y, Z                 ; end point of a line light

; Mirror direction
MIRROR_DIRECTION = …              ; whether to mirror the direction as well (auto-detected by default)

; Wing interaction
AFFECTED_BY_WING = -1             ; index of an adjustable wing that affects this light (-1 = none)
AFFECTED_BY_WING_LUT = …         ; LUT mapping wing angle to light intensity

; Blinking
BLINKING_PATTERN = …              ; LUT-based blinking pattern (see Emissive Objects article for details)
BLINKING_DURATION = …             ; duration of a full blinking cycle in seconds

; Volumetric
VOLUMETRIC_LIGHT = 0              ; enable volumetric light effect (expensive)
SKIP_LIGHT_MAP = 0                ; stop light from contributing to bounced light map
```

### Headlights

Headlight sections: `[LIGHT_HEADLIGHTS]` (shared) and `[LIGHT_HEADLIGHT_0]`, `[LIGHT_HEADLIGHT_1]`, etc.

In addition to common parameters, headlights support:

```ini
[LIGHT_HEADLIGHT_0]
; Spot shape (specific defaults for headlights)
DIRECTION = 0, -0.2, 1
SPOT = 48                          ; default depends on car year (narrower for older cars)
SPOT_SHARPNESS = 0
SPOT_EDGE = 0.04, 0.03, 0.03      ; RGB color fringe, defaults depend on car "modernness"
SPOT_EDGE_SHARPNESS = 50           ; defaults depend on car "modernness"
SPOT_UP = 0.1, 1, 0                ; "up" direction for the light cone (tilted slightly for left/right-hand drive)

; Second spot (the wider, softer ambient cone around main headlights)
SECOND_SPOT = 120                   ; angle of the wider cone in degrees
SECOND_SPOT_SHARPNESS = 0.5
SECOND_SPOT_SKIP = 0.3             ; blends the transition between main and second spot
SECOND_SPOT_RANGE = 16             ; range of the second spot in meters
SECOND_SPOT_INTENSITY = 0.21       ; intensity multiplier for the second spot

; Popup headlights
POPUP_ENABLED = 1                  ; enable animated popup behavior
POPUP_START = 0.05                 ; popup animation fraction at which light starts (0…1)
POPUP_END = 0.7                    ; popup animation fraction at which light is fully on
POPUP_SECOND_SPOT_INITIAL_VALUE = 0.4  ; initial second spot value during popup
POPUP_SECOND_SPOT_EXP = 0.6       ; exponent for second spot animation during popup
POPUP_EDGE_OFFSET = 0.5           ; edge offset animation during popup
POPUP_EDGE_EXP = 0.3              ; exponent for edge animation during popup

; Low beam behavior
LOWBEAM_MULT = 0.5                ; brightness multiplier when in low beam mode (0…1; 0.5 means 50% dimmer)
LOWBEAM_RANGE_MAX = 70            ; maximum range in low beam mode (meters)
LOWBEAM_RANGE_MULT = 0.8          ; range multiplier for low beams
LOWBEAM_RANGE_ONCOMING_MULT = 0.4 ; range multiplier when oncoming car is detected (depends on car "modernness")

; Shadows
SHADOWS_CULL_MODE =                ; cull mode for shadow rendering

; Prefer front/rear
PREFER_FRONT = -1                  ; for extended emissive matching: 1 = prefer front, 0 = prefer rear, -1 = auto
```

### Brake lights

Brake light sections: `[LIGHT_BRAKES]` (shared) and `[LIGHT_BRAKE_0]`, `[LIGHT_BRAKE_1]`, etc.

```ini
[LIGHT_BRAKE_0]
DIRECTION = 0, 0, -1               ; default: pointing backward
SPOT = 155                          ; default depends on car "modernness" (175 for older cars)
SPOT_SHARPNESS = 0.4                ; default depends on car "modernness"
SPOT_EDGE = 0.12, 0.12, 0.12       ; default depends on car "modernness"
SPOT_EDGE_SHARPNESS = 10
```

Default range is 5 meters. Brake lights are bound to the brake pedal and automatically include off state for tail lights when headlights are on.

### Reverse lights

Reverse light sections: `[LIGHT_REVERSE]` (shared) and `[LIGHT_REVERSE_0]`, `[LIGHT_REVERSE_1]`, etc.

```ini
[LIGHT_REVERSE_0]
DIRECTION = 0, 0, -1
SPOT = 155                          ; default depends on car "modernness"
SPOT_SHARPNESS = 0.4                ; default depends on car "modernness"
SPOT_EDGE = 0.12, 0.12, 0.12       ; default depends on car "modernness"
SPOT_EDGE_SHARPNESS = 0
```

Default range is 3 meters. Activated automatically when car is in reverse gear.

### KERS lights

KERS light sections: `[LIGHT_KERS]` (shared) and `[LIGHT_KERS_0]`, `[LIGHT_KERS_1]`, etc. Only for cars with KERS/ERS systems — these show up as red glowing lights (auto-detected from red-tinted emissive meshes in brake light areas).

```ini
[LIGHT_KERS_0]
DIRECTION = 0, 0, -1
SPOT = 155
SPOT_SHARPNESS = 0.4
SPOT_EDGE = 0.12, 0.12, 0.12
SPOT_EDGE_SHARPNESS = 10
```

Default range is 3 meters.

### Turn signals

Turn signal sections: `[LIGHT_TURNSIGNALS_LEFT]` / `[LIGHT_TURNSIGNALS_RIGHT]` (shared) and `[LIGHT_TURNSIGNAL_LEFT_0]`, `[LIGHT_TURNSIGNAL_RIGHT_0]`, etc.

```ini
[LIGHT_TURNSIGNAL_LEFT_0]
DIRECTION = …                      ; auto-detected from mesh normals, usually pointing to the side
SPOT = 175
SPOT_SHARPNESS = 0.6
SPOT_EDGE = 0.12, 0.12, 0.12       ; default depends on car "modernness"
SPOT_EDGE_SHARPNESS = 0
```

Default range is 2.4 meters. Turn signals are one-sided (not mirrored). Multiple turn signal lights per side are supported (e.g. one at the front, one at the rear).

### Cornering lamps

Cornering lamp sections: `[LIGHT_CORNERINGLAMP_LEFT]` / `[LIGHT_CORNERINGLAMP_RIGHT]` (shared) and `[LIGHT_CORNERINGLAMP_LEFT_0]`, `[LIGHT_CORNERINGLAMP_RIGHT_0]`, etc. Same parameters as turn signals.

Default range is 4.8 meters (wider than turn signals) and default fade distance is 90 meters.

### Open door lights

Open door light sections: `[LIGHT_OPENDOORS]` (shared) and `[LIGHT_OPENDOORS_0]`, `[LIGHT_OPENDOORS_1]`, etc.

```ini
[LIGHT_OPENDOORS_0]
DIRECTION = 0, -1, -0.15           ; default: pointing down and slightly backward
SPOT = 160
SPOT_SHARPNESS = 0.8
```

Default range is 2 meters. These are activated when doors are opened and cast shadows by default.

### LED panel lights

LED panel light sections: `[LIGHT_LED_PANEL]` (shared) and `[LIGHT_LED_PANEL_0]`, `[LIGHT_LED_PANEL_1]`, etc. These are for cars with LED number/position panels (like in endurance racing).

```ini
[LIGHT_LED_PANEL_0]
POSITION = …                       ; auto-detected from LED panel position
DIRECTION = …                      ; auto-detected from LED panel direction
SPOT = 180
SPOT_SHARPNESS = 0.6
MIRROR = 0
COLOR = 1, 1, 1, 8
```

Default range is 5 meters.

### Extra lights

Extra light sections: `[LIGHT_EXTRA]` (shared, for the auto-guessed dashboard light) and `[LIGHT_EXTRA_0]`, `[LIGHT_EXTRA_1]`, etc. Extra lights are used for dashboard lighting, underglow, custom light bars, and anything else that doesn't fit other categories.

There are three ways to define an extra light. As a line light:

```ini
[LIGHT_EXTRA_1]
LINE_FROM = 0.4, 0.1, -0.9
LINE_TO = 0.4, 0.1, 0.9
COLOR = 10                         ; or use COLOR_FROM and COLOR_TO for gradient
COLOR_FROM = 0, 1, 0
COLOR_TO = 1, 0, 0
```

As a point or spot light:

```ini
[LIGHT_EXTRA_1]
POSITION = 0, 0.5, 1
DIRECTION = 0, -1, 0
COLOR = 1, 1, 1, 5
SPOT = 120
SPOT_SHARPNESS = 0.3
SPOT_EDGE = 0.12, 0.12, 0.12
SPOT_EDGE_SHARPNESS = 10
MIRROR = 0.5
```

Extra-light-specific parameters:

```ini
[LIGHT_EXTRA_1]
; Binding to car state
BIND_TO_HEADLIGHTS = 1            ; activate with headlights (set to 0 to disconnect)
                                    ; you can also use extended values as a second parameter:
                                    ; "1, EXCLUDING_HIGHBEAMS_FLASH" or "1, INCLUDING_HIGHBEAMS_FLASH"
BIND_TO_HIGHBEAM = 0              ; activate only with high beams
BIND_TO_LOWBEAM = 0               ; activate only with low beams
BIND_TO_BRAKELIGHTS = 0           ; activate with brake lights
BIND_TO_EXTRA_A = 0               ; bind to Extra A switch (also BIND_TO_EXTRA_B, _C, _D)
NOT_WITH_HEADLIGHTS = 0           ; disable this light when headlights are on

; Lag (for smooth transitions)
LAG = 0                            ; general lag for on and off transitions (seconds)
LAG_ON = 0                         ; lag for turning on (overrides LAG)
LAG_OFF = 0                        ; lag for turning off (overrides LAG)

; Other
SKIP_LIGHT_MAP = 1                 ; don't contribute to bounced light map (default 1 for extra lights)
VOLUMETRIC_LIGHT = 0               ; volumetric light effect
```

### Brake disc lights

Brake disc light sections: `[LIGHT_BRAKEDISCS]` (shared), `[LIGHT_BRAKEDISCS_FRONT]`, `[LIGHT_BRAKEDISCS_REAR]`. These simulate the glow of hot brake discs.

```ini
[LIGHT_BRAKEDISCS_FRONT]
ACTIVE = 1                         ; enable front brake disc lights
COLOR = 1, 0.5, 0, 1.2            ; glowing color (orange by default)
POSITION = 0, 0, 0                 ; X is automatically mirrored for left/right
DIRECTION = 1, 0, 0
SPOT = 130
SPOT_SHARPNESS = 0.8
GLOW_BOUNDARY_FROM = 1             ; temperature at which glow begins
GLOW_BOUNDARY_TO = 10              ; temperature at which glow is at maximum

[LIGHT_BRAKEDISCS_REAR]
ACTIVE = 0                         ; rear brake disc lights are disabled by default
```

### License plate lights

Section: `[LIGHT_LICENSEPLATE]`. CSP automatically finds the license plate mesh (using textures `Plate_D.dds` and `Plate_NM.dds`) and adds small lights for it.

```ini
[LIGHT_LICENSEPLATE]
ACTIVE = 1
MESHES = …                         ; override which meshes to use for the license plate (if auto-detection fails)
COLOR = 1, 0.9, 0.8, 2            ; light color
LAYOUT = TWO_ON_TOP                ; light placement layout (see below)
OFFSET = 0, 0.03, -0.05           ; offset from the auto-detected position
SPOT = 170
SPOT_SHARPNESS = 0.9
RANGE = 0.3
RANGE_GRADIENT_OFFSET = 0.5
FADE_AT = 12
FADE_SMOOTH = 8
AFFECTS_TRACK = 0
FALLBACK_EMISSIVE = …             ; emissive multiplier used as fallback on the plate mesh itself

; Mesh filter (to select only part of the plate mesh facing a certain direction)
MESH_FILTER_DIRECTION = 0, 0, -1
MESH_FILTER_OFFSET = 0
```

Available layouts:
- `TWO_ON_TOP` (or `TWO_AT_THE_TOP`): two lights at the top edge of the plate, pointing down (default);
- `ONE_ON_TOP` (or `ONE_AT_THE_TOP`): single centered light at the top;
- `TWO_ON_BOTTOM` (or `TWO_AT_THE_BOTTOM`): two lights at the bottom edge, pointing up;
- `ONE_ON_BOTTOM` (or `ONE_AT_THE_BOTTOM`): single centered light at the bottom;
- `AT_SIDES`: two lights at the sides, pointing inward;
- `NONE`: disable license plate lights.

### Bounced lights

CSP automatically creates "bounced" light sources that simulate headlight and brake light reflections back onto the car. These are generated from actual headlight and brake light parameters.

```ini
[BOUNCED_HEADLIGHTS]  ; or [BOUNCED_BRAKE_LIGHTS]; shared: [BOUNCED]
ACTIVE = 1
MULT = 1, 1, 1, 1                 ; color multiplier
OFFSET = 7                         ; distance of the bounced light from the car (meters)
FALLOFF = 0.7
GRADIENT_OFFSET = 0.8
FADE_AT = 200
FADE_SMOOTH = 50
```

There is also a bounced interior light from headlights (light reflecting onto the ceiling inside the car):

```ini
[BOUNCED_INTERIOR_LIGHT]
ACTIVE = 1
MULT = 1, 1, 1, 1
OFFSET = 0, -1, 3                  ; position offset from driver eyes
DIRECTION = 0, 1, -2
SPOT = 20
SPOT_SHARPNESS = 0.9
RANGE = 3.2
RANGE_GRADIENT_OFFSET = 0.9
```

And a bounced mirror light (light from mirrors reflecting into the interior):

```ini
[BOUNCED_MIRROR_LIGHT]
ACTIVE = 1
DISABLE_WITH_BOUNCED_LIGHT = 0
DISABLE_WITH_EMISSIVE_LIGHT = 0
```

### About guessing

CSP tries to guess most of these parameters from the car's `lights.ini`, emissive objects, car model geometry and textures. Many values also depend on the car's manufacturing year, class (street/race), and other properties from `ui_car.json`. For example:
- Modern cars get sharper headlight edges and narrower spots;
- Racing cars get slightly different second spot and low beam parameters;
- Older cars (before ~1980) get wider, softer headlights;
- KERS lights are only created if red-tinted emissive meshes are found in the brake light area.

If guessing produces wrong results, override only the specific parameters that need fixing — don't copy the entire guessed config, as guessing is constantly being improved. [See also](Cars-–-About-guessed-configs)

### About emissive compatibility fix

CSP automatically detects if extra lights bound to emissive meshes are unreasonably bright (a common issue with older CSP versions) and applies a compatibility fix. To disable this auto-detection, use:

```ini
[BASIC]
NO_NEED_FOR_LIGHTS_FIX = 1
```

Or to force the fix:

```ini
[BASIC]
NEEDS_LIGHTS_FIX = 1
```
