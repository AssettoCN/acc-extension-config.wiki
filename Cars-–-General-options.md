There are some general options for cars, allowing to tweak some things of how patch works with them.

```ini
[BASIC]
RACING_CAR = 0                 ; by default patch uses car class to determine that, uses this value a lot to determine default parameters (for example, racing cars don’t get low beams by default)
OPEN_WHEELER = 0               ; patch uses info on if car is open wheeler or not a lot (for example, for how sparks or tyres would look, or even how car is rendered in rendering queue). it gets that info from “ui_car.json”, but it could be generally more reliable to set it explicitly
RALLY_CAR = 0                  ; similar thing, although rally check is only used for switching headlights to rally mode if it’s a single car race
DIESEL_ENGINE = 0              ; if engine is diesel or not (used for exhaust smoke color)
BRAKES_THRESHOLD = 0.01        ; threshold for brake lights to turn on, of brake pedal
LIGHT_DAMAGE_SPEED_MIN = 80    ; speed for lights to start breaking
LIGHT_DAMAGE_SPEED_MAX = 120   ; speed for lights to fully break
IS_LOW_BEAM_AVAILABLE = 1      ; are low beams an option (by default, they’re available on street cars only)
HEADLIGHTS_ARE_HEADLIGHTS = 1  ; are headlights what they are (some rare racing cars use headlights as a way to animate dashboard or things like that instead)
STOP_LODS_ADJUSTMENT = 0       ; prevents patch from adjusting LODs even if user prefers LODs to work differently (like, forcing LOD B for other cars)
IGNORE_OTHER_CONFIGS = 0       ; set to 1 to ignore other configs that may be available in other places
NO_NEED_FOR_LIGHTS_FIX=1          ; for cars that were made on broken CSP versions; set to 0 if extra lights are extremely bright (auto-guessed by default)

[LIGHTING]
; parameters for fake shadow in the bottom half of the interior, for headlights of cars behind
INTERIOR_FAKE_SHADOW_OPACITY = 0.9  ; opacity
INTERIOR_FAKE_SHADOW_HEIGHT = 0.1   ; its height, or Y coordinate of its boundary
INTERIOR_FAKE_SHADOW_FADE = 0.2     ; how smooth is transition of it

; parameers for fake shadow up top, to stop track lights from lighting up things close to the ceiling 
INTERIOR_FAKE_UPPER_SHADOW_HEIGHT = -0.1  ; its height, or Y coordinate of its boundary
INTERIOR_FAKE_UPPER_SHADOW_FADE = 0.1     ; how smooth is transition of it

; multipliers for emissive values in lights.ini, a way to fix for older cars with dimmer lights
EMISSIVE_MULT = 1                ; general multiplier
EMISSIVE_HEADLIGHTS_MULT = 1     ; multiplier for headlights
EMISSIVE_BRAKELIGHTS_MULT = 1    ; multiplier for brake lights
EMISSIVE_PARKINGLIGHTS_MULT = 1  ; multiplier for parking lights

; other lighting parameters
LIT_MULT = 1                 ; how much car reacts to dynamic lights
SPECULAR_MULT = 1            ; how bright are speculars on the car
FULLY_SHADOWED_INTERIOR = 1  ; if shadows are disabled, or in rear mirror, render interior fully shadowed

[DATA]
DISABLE_ANALOGINSTRUMENTSINI = 1  ; disables “analog_instruments.ini” completely, so you could recreate it with custom analog instruments
DISABLE_LIGHTSINI = 1             ; disables “lights.ini” completely, so you could recreate it with custom emissives (generally, not recommended)
LIGHT_ANIMATION_TIME = 1          ; time for headlights animation, in case you would want to make it more accurate

; these options allow to alter the way lights from “lights.ini” work
LIGHT_SWITCH_LAG_mesh_name = 0.9  ; replace lag for “mesh_name” from “lights.ini”
LIGHT_HEATING_K_mesh_name = 0.9   ; replace heating coefficient for “mesh_name” from “lights.ini”

; temporary and might be removed later on
FAKE_HIGHBEAMS_INDICATOR_mesh_name = 0.9  ; change behavior of some green “mesh_name” dashboard indicator from “lights.ini”, to change its color to blue for high beams

[DRIVER3D_MODEL]
; this section allows to replace driver model, could be handy in car skin config
NAME = driver  ; replace driver model in “driver3d.ini”, skip the kn5 extension!

[DRIVER3D_HIDE_OBJECT_...]
; replace meshes to hide in “driver3d.ini”
NAME = DRIVER:HELMET_SUB0

[KN5]
; prevent patch from optimizing certain meshes in case it causes issues
DISALLOW_MESH_OPTIMIZATIONS = mesh1, mesh2
DISALLOW_MESH_MORE_OPTIMIZATIONS = mesh1, mesh2

[LOADING_SCREEN_DETAILS]
COMMENT = Additional comment  ; message to show during loading along with other car specs (added in 0.1.76)
```