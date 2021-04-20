```
[INCLUDE: common/materials_track.ini]
;;; this is important to not get strange reflections
WaterForceBlending=material:your_water_material

[Material_Water]
Materials = your_water_material
; Meshes = your_pool_mesh         ; also working as usual
Type = pond   ; or sea or pool or river (4 options) or water

; optional (defaults after "="):
UseNormalMapTwice = 0           ; use txNormal as secondary normal map
UseAlphaFromDiffuse = 0         ; use alpha-channel from txDiffuse for blending
UseAlphaFromNormal = 0          ; use alpha-channel from txNormal for blending
UseRecommendedTextures = 1      ; use recommended textures for water normals
UseRecommendedDetailTexture = 0 ; same, but only for secondary normals texture
UnevenWaterFix = 0              ; increase for uneven water meshes. messes up distant reflections 
                                ; a bit, but reduces dark self-reflecting artifacts
```
- on top of that you still can put in this for more water movement
```
[SHADER_REPLACEMENT_...]
MATERIALS=your_water_material
DEPTH_MODE=NORMAL
SHADER=stPerPixelNM_UVflow
PROP_0 = offsetDSpeed, -0.01, 0.0  ; x/y speed/direction
PROP_1 = offsetNMSpeed, -0.01, 0.0
; IS_TRANSPARENT=1
RESOURCE_1=txNormal
RESOURCE_TEXTURE_1=water_norm.dds  ; reference to texture from KN5
RESOURCE_2=txDetailNM
RESOURCE_TEXTURE_2=water_norm.dds
