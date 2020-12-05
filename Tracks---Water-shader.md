```
[INCLUDE: common/materials_track.ini]

[Material_Water]
Materials = your_water_material
; Meshes = your_pool_mesh         ; also working as usual
Type = pond   ; or sea or pool or river (4 options) or water, you can see in code below ;)

; optional (defaults after "="):
UseNormalMapTwice = 0           ; use txNormal as secondary normal map
UseAlphaFromDiffuse = 0         ; use alpha-channel from txDiffuse for blending
UseAlphaFromNormal = 0          ; use alpha-channel from txNormal for blending
UseRecommendedTextures = 1      ; use recommended textures for water normals
UseRecommendedDetailTexture = 0 ; same, but only for secondary normals texture
UnevenWaterFix = 0              ; increase for uneven water meshes. messes up distant reflections 
                                ; a bit, but reduces dark self-reflecting artifacts
```
![Imgur Image](https://i.imgur.com/X8QiLyal.png)