Requires enabling extended physics for tracks

surfaces.ini
```ini
[SURFACE_0] 
WAV_PITCH=extended-0
```

EXT_CONFIG parameters:

```ini
[COLLISION_PARAMS_...]
MESHES=?WALL?  ; of course, it would be better to list only soft walls here
SOFT_ERP=0.6
SOFT_CFM=0.001
MAX_DEPTH=0.5
BOUNCE=0.5
FRICTION=0.1
INTENSITY=0.1

[DEFORMING_WALLS]
MESHES = 
; defaults shown here
MAX_DEPTH = 1.0
RESTORATION_LAG = 0.8
DEPTH_MULT = 1.0  ; x,y,z possible, single value = same for all
RADIUS_MULT = 1.0  ; x,y,z possible
TESSELLATION = 1
TESSELLATION_DISTANCE = 20.0, 100.0
TESSELLATION_FACTOR = 10.0, 3.0
```

Relevant ODE documentation for ERP and CFM params: http://ode.org/ode-latest-userguide.html#sec_3_8_0

