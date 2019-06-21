With patch, you can alter volume of specific audio events, or use extra parameters in your soundbank.

### Syntax:

That’s how volumes can be adjusted:

```ini
[AUDIO_VOLUME]
ENGINE_EXT = 1.0
ENGINE_INT = 1.0
GEAR_EXT = 1.0
GEAR_INT = 1.0
BODYWORK = 1.0
WIND = 1.0
DIRT = 1.0
DOWN_SHIFT = 1.0
HORN = 1.0
GEAR_GRIND = 1.0
BACKFIRE_EXT = 1.0
BACKFIRE_INT = 1.0
TRACTION_CONTROL_EXT = 1.0
TRACTION_CONTROL_INT = 1.0
TRANSMISSION = 1.0
LIMITER = 1.0
TURBO = 1.0
```

Another feature is that you can add new parameters in audio soundbanks:

```ini
[AUDIO_PROPERTIES]
TURBO_THROTTLE = 1    ; for turbo sound, “throttle” input, same as in engine event
ENGINE_EXT_BOOST = 1  ; for exterior engine sound, “boost” input, same as in turbo event
ENGINE_INT_BOOST = 1  ; for interior engine sound, “boost” input, same as in turbo event
```

### New sound events:

Patch adds new car sound event as well:

- `/transmission_ext`: similar to `transmission` event, but for exterior;
  - Parameters: `drivetrain_speed` and `throttle`, same as with `transmission` event.

Also, there are some events which could be customized in soundbank, but if they’re missing, generic ones will be used:

- `/rain_ext`: sound of rain hitting car for exterior cameras;
  - Parameters: `intensity` from 0 to 1, and `speed` for speed in km/h;
- `/rain_int`: sound of rain hitting car for interior cameras; 
  - Parameters: `intensity` from 0 to 1, and `speed` for speed in km/h;
- `/wiper_ext`: sound of moving wipers car for exterior cameras;
  - Parameters: `state` for animation status, to sync wipers movement with sound;
- `/wiper_int`: sound of moving wipers car for interior cameras; 
  - Parameters: `state` for animation status, to sync wipers movement with sound.

### Features to add later:

- More events to adjust;
- New car sound events (?);
- More parameters for new soundbanks (?).