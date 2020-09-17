If you’re making a new track, this isn’t something that would be helpful (just please make sure to smooth out normals where needed), but if you’re making a config for an existing track, you might have an issue with some of surfaces of said track not being smooth. It becomes especially noticeable with Rain FX where reflections in puddles break apart. Now there is a quick and easy way to fix it with a config.

### Syntax:

```ini
[SMOOTH_NORMALS_...]
MESHES = mesh0, …         ; list of affected meshes
MATERIALS = material0, …  ; list of affected materials
PRECISION = 0.0001        ; smoothing threshold
NORMAL_CONTRIBUTION = 0   ; how much normals would be taken into consideration to detect edges
```

The way it works, it would take all found meshes, find all vertices that are closer to each other than `PRECISION` and average their normals. If `NORMAL_CONTRIBUTION` is non-zero, it would be added to vertex position during grouping stage, thus allowing to keep some edges. Usually though, using it on something like a piece of asphalt, there is no need to use that parameter.
