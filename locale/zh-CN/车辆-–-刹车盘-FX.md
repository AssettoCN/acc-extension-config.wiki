# 车辆 – 刹车盘 FX
> 汉化标题：车辆 – 刹车盘 FX
> 原文标题：Cars – Brake Disc FX
> 汉化更新时间：2026-01-13 00:00:00 +0800
> 英文原文最新更新时间：2024-05-08 11:59:40 +0200

新的刹车盘着色器，具有各向异性光照、动态磨损和新的加热效果。

<a href="https://gfycat.com/AdorableJampackedFantail"><img src="https://thumbs.gfycat.com/AdorableJampackedFantail-size_restricted.gif" height="400" ></a>
<a href="https://gfycat.com/AdeptIdealisticIlladopsis"><img src="https://thumbs.gfycat.com/AdeptIdealisticIlladopsis-size_restricted.gif" height="400" ></a>

*不用担心孔洞发光过早的问题，现在已经修复了。*

补丁会查找所有使用 `ksBrakeDisc` 着色器的网格，并将其切换到 `ksBrakeDiscFX`，添加一些参数使整体生效。如果您将 `ksBrakeDisc` 用于其他用途，可以通过设置禁用整个功能：

### 基本设置（如有需要，推荐更改）

```ini
[BRAKEDISC_FX]
ACTIVE = 1             ; 设置为 0 以禁用整个功能，如果车辆将 ksBrakeDisc 着色器用于其他用途
CERAMIC = 0            ; 使用陶瓷外观
CARVED = 0             ; 添加一点雕刻，径向线条（着色器计算速度快）
CARVED_FREQUENCY = 20  ; 增加以制作更多线条
GLOW_OFFSET = 0.8      ; 增加以使受热和磨损的中心更向中心偏移，减少以使其更向外部区域偏移；使用 0.5 时，它将在中间

; 补丁从 txDiffuse 的 alpha 通道猜测孔洞。孔洞不会发光或反射东西，看起来是黑的：
ALPHA_MASK = 0.1, 0.2  ; 孔洞是 alpha 低于 0.1 的所有内容，alpha 高于 0.2 的所有内容都不是孔洞，介于两者之间的是过渡

; 补丁还可以根据亮度和法线纹理估计凹陷。凹陷发光有延迟（但在完全加热时，发光更多）并且有一点遮挡：
LUMINOCITY_MASK = 0.01, 0.02  ; 所有比 0.01 暗的东西都是凹陷
NORMAL_MASK = 0.5, 0.3        ; 所有背向超过 50% 的东西都是凹陷

; 补丁会尝试从其网格猜测刹车盘的大小及其内部区域，但如果失败：
DISC_RADIUS = 0.25           ; 刹车盘的半径
DISC_INTERNAL_RADIUS = 0.15  ; 刹车盘内部部分的半径

; 另一个特性是补丁会用轮辋遮蔽反射，阻止刹车盘在从某个角度看时反射天空。默认情况下，它会使用“tyres.ini”中的轮辋半径和 60% 的车轮宽度（用于刹车盘和外部部分之间的距离），如果需要可以更改：
RIM_RADIUS = 0.35  ; 轮辋的内部半径
RIM_HEIGHT = 0.2   ; 刹车盘表面和轮辋垂直表面之间的距离
```

要分别自定义前或后刹车盘，请使用 `[BRAKEDISC_FX_FRONT]` 或 `[BRAKEDISC_FX_REAR]`。作为示例给出的设置在大多数情况下是默认值。

### 调试设置

```ini
[BRAKEDISC_FX]
DEBUG = 0  ; 设置为 1 以高亮形状：
    ; • 青色代表实际的圆盘；
    ; • 黄色代表凹陷；
    ; • 深蓝色代表内部部分；
    ; • 粉色代表外部部分；
    ; • 红色代表边界；
    ; • 黑色代表孔洞。
WEAR_FORCE = 0.5  ; 强制特定的磨损水平
GLOW_FORCE = 0.5  ; 强制特定的发光水平
```

### 其他设置（不推荐更改）

```ini
OVERRIDE_NORMAL_MAP = 1   ; 设置为 0 以使用原始法线贴图
OVERRIDE_DIFFUSE_MAP = 1  ; 设置为 0 以使用原始漫反射贴图
WEAR_MULT = 1.0           ; 请不要更改此项，除非您想将其设置为 0 或其他值；通用乘数可能会在未来更改
GLOW_MULT = 1.0           ; 调整发光强度
ROUGHNESS = 0.2, 0.9      ; X 和 Y 材质粗糙度，提供径向各向异性高光

; 以下材质设置成对出现：第一个数字用于新盘，第二个用于磨损盘。默认值取决于它是陶瓷盘还是非陶瓷盘：
REFLECTION_F0 = 0.08, 0.44      ; 基础反射强度；陶瓷：0.16, 0.44
REFLECTION_SHARPNESS = 10, 200  ; 即反射模糊度的 ksSpecularEXP；陶瓷：10, 10
SPECULAR = 0.5, 1               ; 高光强度

```

请避免编辑这些设置，尤其是材质设置，除非您需要重新创建一些不寻常的材质。如果是常规金属或陶瓷盘且默认设置不好，让我们讨论一下。我真的希望能看到 AC 内容变得更加标准化。

### 猜测

默认情况下，补丁会将陶瓷刹车分配给不早于 1990 年的赛车和开轮式赛车，以及一些 2004–2010 年后制造的运动型汽车。[另请参阅](车辆-–-关于猜测配置)

### 稍后添加的功能

- 调整磨损强度。
