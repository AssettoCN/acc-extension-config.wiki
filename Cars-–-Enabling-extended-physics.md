To make sure everybody is racing in the same conditions, to use any features of extended car physics, you need to enable extended physics first. For that, open `car.ini`, find `[HEADER]` section and add `extended-` to `VERSION` value as prefix, like so:

```ini
[HEADER]
VERSION=extended-2
```

The idea is that original AC, if it would encounter that `VERSION` value, would crash (because it can’t parse this value as integer). Custom Shaders Patch, on the other hand, would catch this value, stop AC from crashing and mark loading car as a car which can use extended physics.
