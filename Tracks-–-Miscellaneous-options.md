A bunch of small things that might be interesting to configure.

### Spectator flashes:

CSP update 0.1.77 adds camera flashes for track spectators triggered automatically in areas with spectators when something interesting is happening close to them. To activate them, use something like:

```ini
[CONDITION_...]
NAME = CROWD_FLICKERING_NEW
INPUT = SUN
LUT = (|0=0|85=0|85=1|180=1)

[SPECTATORS]
FLASH_INTENSITY = CROWD_FLICKERING_NEW
```

Or just set a fixed value instead of condition, like 1. Or set it to 0 if flashes are inappropriate on your track (or don’t, it’s the default value).

### Distant geometry:

<img src="https://files.acstuff.ru/shared/QBdC/20220509-185038-shuto_revival_project_beta-ks_audi_a1s1.jpg" width=380>

Simply use `[Material_DistantGeometry]` from “materials_track.ini” to make a mesh visible no matter how far it is. However, if it’s too far, some Z-fighting issues might start to appear. In such case you can simply draw those meshes first (by arranging draw order accordingly) in the correct order with depth testing set to `LESSEQUAL`.

### Flammable materials:

![Some materials can be set on fire](https://thumbs.gfycat.com/ExcellentSoggyLadybird-size_restricted.gif)

To activate, add to your `[SHADER_REPLACEMENT_...]`:

```ini
ATTRIBUTE_0 = ParticlesFX.Flammable, 1
```

Or simply use `[Material_Bale]` from “materials_track.ini”. Currently only hay material gets darker as it burns, let me know if any other shaders need that behavior. And preferably consider keeping flammable meshes relatively simply, it does a bit of raycasting for flames spreading and what not.
