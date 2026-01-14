# 通用-–-Extra-FX标志  
> 汉化标题：通用-–-Extra-FX标志  
> 原文标题：General-–-Extra-FX-flags  
> 汉化更新时间：2026-01-14 00:00:00 +0800  
> 英文原文最新更新时间：2021-12-22 19:41:58 +0300  

Extra FX 是 Custom Shaders Patch 的另一个扩展，它基于场景的深度和法线信息添加了大量屏幕空间效果，如局部反射、SSAO、反弹光、体积大灯或时间抗锯齿。为了让整个系统正常工作，它需要第二次渲染场景（在主渲染通道之前），以准备法线缓冲区和额外数据，如用于运动模糊的运动缓冲区，或用于 SSLR 的反射信息。

# 关于非透明透明和窗口

这些效果在这里的实现方式是为了处理车窗和类似表面，几乎所有这些透明表面都会被渲染在这些 Extra FX 缓冲区中，所以它们看起来是不透明的。一个例外是从内部看的车窗，默认情况下它们不会在 Extra FX 缓冲区中渲染，甚至会被排除在主渲染通道之外，只有在 Extra FX 效果应用之后才会被绘制。正如你所想象的那样，它们会覆盖所有效果，但这对于内饰镜头来说通常是首选行为。

举个例子，这是这个场景：

[![Original shot](https://i.imgur.com/XT3669h.jpg)](https://i.imgur.com/XT3669h.jpg)

这就是它在 Extra FX 缓冲区中的样子：

[![AO and bounced light](https://i.imgur.com/Hv9Olci.jpg)](https://i.imgur.com/Hv9Olci.jpg)
[![Local reflections](https://i.imgur.com/Kh9H7R8.jpg)](https://i.imgur.com/Kh9H7R8.jpg)

因此，Extra FX 不会影响玻璃后面的任何东西，窗户的反射可能看起来很奇怪，但请注意侧后视镜是如何在侧窗上反射的，同时侧窗也在侧后视镜上反射。将它与《黑手党 3》中的反射进行比较：

[![Screenshot from https://mafiagame.com/](https://i.imgur.com/QmyW1rs.jpg)](https://i.imgur.com/QmyW1rs.jpg)

现在，回到正题。有时你可能想要覆盖这种行为。一些挡风玻璃上的弹出式仪表被错误地运动模糊，或者一些前大灯玻璃真的很需要下面的局部反射等等。你可以像往常一样使用扩展配置来实现：

```ini
[EXTRA_FX]
DELAYED_RENDER = ...  ; 所有参数都是网格列表
SKIP_GBUFFER = ...
MASK_GBUFFER = ...
BLEND_GBUFFER = ...
AUTOFIX = 1   ; 1 是默认值
```

但有一点需要注意的是，你必须非常小心使用这些选项。就像该领域的大多数事物一样，这里的所有东西都是一堆妥协的 hack。不同的情况可能需要不同的解决方案。

- `DELAYED_RENDER`：简单地在 Extra FX 中跳过网格，并在 Extra FX 应用之后绘制它。适用于汽车中的弹出式仪表，即位于仪表盘上方、挡风玻璃上方的仪表。

  请记住，由于这些网格是单独渲染的，它们不会像汽车那样获得类似的照明调整。内饰反射的遮罩对它们也不起作用。并且如果启用了 TAA，即使设置中启用了 MSAA，它们也不会获得 MSAA。所以，真的，对于大多数情况来说，这不是一个很好的选择。

- `SKIP_GBUFFER`：在 Extra FX 中跳过网格，同时仍然在主渲染通道中正常渲染它。可能适用于在某些情况下几乎不可见的非常透明的东西，如仪表盘仪表上方的玻璃（并且该玻璃仍然会正确地获得内饰反射遮罩）。

  但是，如果跳过的网格不是很透明，它可能看起来很糟糕：
  [![Porsche 911 4.0 by Singer, made by Ben O'Bro, Arch](https://i.imgur.com/s82OVvN.png)](https://i.imgur.com/NpPaIOJ.jpg)

  请注意，玻璃后面的某物的反射看起来就像在它前面一样。

- `MASK_GBUFFER`：新添加的仍然有些实验性的选项，但我相信它应该适用于大多数 `SKIP_GBUFFER` 失败的情况。

  它不是完全跳过网格，而是仍然在 Extra FX 缓冲区中渲染，但以一种完全不同的方式，减弱反射以使 SSLR 考虑到这一点。它仍然会在诸如 SSAO 之类的东西上产生伪影，但在讨论前大灯玻璃之类的东西时，与 SSLR 相比，这些伪影通常不那么明显。你自己比较一下：
  [![Click to see full screenshots](https://i.imgur.com/L1B3mmh.png)](https://i.imgur.com/LfX4osB.jpg)

- `BLEND_GBUFFER`：用于叠加层的选项，该叠加层应该只稍微改变一些属性（如反射强度），而根本不改变底层表面的形状。如果贴纸需要与一些平滑渐变混合，则很有用。

- `AUTOFIX`：为这些标志添加一些自动猜测，例如标记赛道的凹槽。

# 关于运动模糊和 TAA

这些也有一些问题，带有调整行为的选项。

```ini
[EXTRA_FX]
ROTATING_FILTER = ...  ; 所有参数也仍然是网格列表
MOVING_FILTER = ...
GLASS_FILTER = ...
```

- `ROTATING_FILTER`：将节点标记为旋转，以便在执行运动模糊和 TAA 时忽略旋转。不需要将其添加到指针之类的东西上，但如果你有一个看起来全故障的快速旋转风扇，这就是解决方案。车轮默认情况下会被添加到这里。

  <details><summary>为什么这样？</summary>

  要执行运动模糊，着色器需要知道像素自上一帧以来移动的方向（和速度）。想象一个旋转车轮的区域：

  [![Oh my](https://i.imgur.com/FFObVa6.png)](https://i.imgur.com/FFObVa6.png)

  它上一帧在点 A，现在在点 B，但简单的减法给了着色器一个完全错误的移动方向！所以如果它要模糊这样的东西，车轮看起来会很不幸，以某种方式同时泄漏进和泄漏出。我还没能弄清楚大公司是如何处理它的（一种方法可能是保留倒数第二帧并做一些聪明的曲线插值，但运动模糊着色器已经很昂贵了），至少完全忽略旋转让它看起来不疯狂了。

  </details>

- `MOVING_FILTER`：最近添加的 TAA 改进之一是现在它会比较物体以减少重影。默认情况下，Custom Shaders Patch 将整辆车标记为移动实体，但是，例如，如果你想减少模拟仪表的重影，将它们列在这里，它们将被标记为单独移动的东西。对于汽车，默认值是 `ARROW_?, STEER_?, SHIFT_?`。

- `GLASS_FILTER`：TAA 的另一个选项，用于将表面切换到快速响应模式。TAA 会减少对前一帧的关注，从而提高反应速度，但可能会增加锯齿。对于数字仪表（顶部玻璃或后面的表面）、导航屏幕或一些窗户很有用，如果相机移动通过会给窗户后面的东西产生太多重影。

你可以在 Extra FX 调试应用程序中使用调试模板视图来检查哪个网格被标记为什么。亮紫色的区域是快速响应的区域。

# 关于半透明 Grass FX

默认情况下，来自 Grass FX 的程序化草不会被渲染在 G-buffer 中，从而将时间几乎减半。在大多数具有低草和哑光表面的赛道上，这完全没问题，然而在一些具有高草或后面的反射表面（如水）的赛道上，草似乎会出现故障并透明。要修复这个问题，请使用：

```ini
[EXTRA_FX]
FORCE_GRASSFX_GBUFFER_PASS = 1
```

Extra FX 设置中也有一个选项可以为所有赛道启用该通道。
