If needed, you can create a soundbank for a track, and attach various audio events to different points on a track. [Here is an example](https://mega.nz/#!LhZx3YyR!Qe6DoRgMZ5KeQHNiy0WcnM4WfxbA8w5N0fpfiYH9-CE).

For it to work, you need to locate files like so:

- `content/tracks/<trackfolder>`
  - `extension/`
    - `sfx/`
      - `GUIDs.txt`
      - `sfx.bank`
    - `ext_config.ini`

And in “ext_config.ini”, write:

```ini
; First, it needs to define soundbank to use:

[SOUNDBANK_0]
BANK = sfx/sfx.bank    ; as you can see here, you can name those files differently
GUIDS = sfx/GUIDs.txt  ; but for a start, name them like that, just in case

; Then, define events in soundbank

[EVENT_0]
ID = event/path      ; event path, as you can see it in GUIDs.txt
REVERB_RESPONSE = 1  ; should event respond to reverb

; Positioning:
POSITION = 0, 0, 0   ; X, Y and Z coordinates for an event 
                     ; you can use debugging python app to check camera position:
                     ; https://github.com/ac-custom-shaders-patch/acc-extension-apps/tree/master/apps/python/AccExtHelper
DIRECTION = 0, 0, 1  ; direction of audio event

; Volumes:
VOLUME = 1                  ; base volume
CAMERA_INTERIOR_MULT = 0.2  ; volume multiplier for interior cameras
CAMERA_EXTERIOR_MULT = 1    ; volume multiplier for exterior cameras like chase cam
CAMERA_TRACK_MULT = 1       ; volume multiplier for track cameras

; Parameters:
INPUT_KEY_0 = some_parameter
INPUT_VALUE_0 = 0.5
INPUT_KEY_1 = different_parameter
INPUT_VALUE_2 = 1.5

; You can, of course, use same event in several points, with different parameters:

[EVENT_1]
ID = event/path
POSITION = 0, 0, 10
; and so on

; And, in case you would need something more complex, for each number, such as
; volume, volume multiplier or input value, you can use a varying value instead
; of a constant. How to get them? As usual, with good old conditions.

[CONDITION_0]
; This condition will return 0 during the day, and 1 at night:
NAME = NIGHT_VOLUME
INPUT = SUN
LUT = (| 0=0 | 88=0 | 88=1 | 180=1 |)
LAG = 0.97

[EVENT_2]
ID = event/path
INPUT_KEY_0 = some_parameter
INPUT_VALUE_0 = NIGHT_VOLUME
; and so on
```

Hopefully that would help you. If you have any questions, or feature requests, please let me know.