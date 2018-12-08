This page is very far from ready yet. Just added a bunch of color transformations, but it looks like some of them are broken. As soon as proper functioning list will be collected, I’ll update the page.

### Syntax:

Here is how you can adjust size of metering area for auto-exposure if needed:

```ini
[EXT_AUTO_EXPOSURE]
METERING_AREA_SIZE=0.2, 0.2    ; size of metering area (X and Y), where 1 is either full width or height
METERING_AREA_OFFSET=0.0, 0.1  ; offset from center, same units
METERING_AREA_DEBUG=0          ; set to 1 to see that area highlighted
```

And here is how you can define color transformations in specified order:

```ini
[EXT_COLOR_CORRECTION_0]
TYPE=BIAS_RGB
RGB=-0.05

[EXT_COLOR_CORRECTION_1]
TYPE=MODULATION_RGB
RGB=1.2

[EXT_COLOR_CORRECTION_2]
TYPE=FADE_RGB
RGB=0.2, 0.1, 0.2
EFFECT_RATIO=0.2

[EXT_COLOR_CORRECTION_3]
TYPE=MONOTONE_RGB_SAT_MOD
RGB=1.2, 1, 1
SATURATION=1.2
MODULATION=0.2
```

### Supported color transformation types:

- Without parameters: `GRAYSCALE`, `NEGATIVE`;
- With single number `VALUE` parameter: `SATURATION`, `BRIGHTNESS`, `CONTRAST`, `BIAS`, `SEPIA_TONE`;
- With three numbers `RGB` parameter: `SATURATION_RGB`, `MODULATION_RGB`, `CONTRAST_RGB`, `BIAS_RGB`;
- With various parameters: 
  - `TEMPERATURE` (parameters: `TEMPERATURE_K`, value; `LUMINANCE`, number);
  - `WHITE_BALANCE` (parameters: `TEMPERATURE_K`, value; `LUMINANCE`, number);
  - `MONOTONE_RGB` (parameters: `RGB`; `EFFECT_RATIO`, number);
  - `MONOTONE_RGB_SAT_MOD` (parameters: `RGB`; `SATURATION`, number; `MODULATION`, number);
  - `FADE_RGB` (parameters: `RGB`; `EFFECT_RATIO`, number);
  - `HUE` (parameters: `HUE`, number; `KEEP_LUMINANCE`, flag);
  - `HSB` (parameters: `HUE`, number; `SATURATION`, number; `BRIGHTNESS`, number; `KEEP_LUMINANCE`, flag).

### Transformations under investigation:

##### Will be removed, or renamed, or parameters might be renamed, as soon as I figure out what’s the logic behind them. Please, don’t use them until then if not for testing.

  - `MONOTONE_HUE` (parameters: `RGB`, not actual red, green and blue; `V`, flag);
  - `MONOTONE_HUE_X` (parameters: `RGB`, not actual red, green and blue; `X`, value; `V`, flag);
  - `BIAS_HSI_RGB` (parameters: `RGB`, for hue in radians, saturation and intensity (?); `VALUE`; appears to work as bias);
  - `MODULATION_HUE_RGB` (parameters: `RGB`; `KEEP_LUMINANCE` flag; looks broken).
