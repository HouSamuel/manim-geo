# manim‑geo
`manim‑geo`是一个为`manim`打造的尺规作图专用扩展库\
基于原生`manim`的`VGroup`、`Animation`、`AnimationGroup`，可通过`self.play()`播放动画

## 已实现的功能
- 圆规，可以控制圆规到指定位置，或者用圆规画一个弧
- 尺子，也可以控制尺子到指定位置，或者用尺子画一个线段

## 示例


https://github.com/user-attachments/assets/1d6aa28e-ae67-4216-adab-e21895fee835



## 如何使用
目前建议直接克隆仓库，后面会尝试支持`pip`安装\
在`main.py`中直接`from manim_geo import *`就行了\
正常继承`Scene`就行了，没有自定义场景，可以兼容其他人需要继承自定义场景的库\
在代码中先定义一个圆规或尺子`cp = Compass(A, B, 10, NORMAL)`\
播放动画使用`self.play(Compass.Create(cp, run_time=0.5))`

## Compass 功能

| 方法 | 简述 |
|------|------|
| `Compass.MoveNiddle(compass, target, ...)` | 移动针尖到目标位置 |
| `Compass.MovePen(compass, target, ...)` | 移动笔尖到目标位置 |
| `Compass.Rotate(compass, angle, ...)` | 绕针尖旋转一定角度 |
| `Compass.RotateTo(compass, angle, ...)` | 绕针尖旋转到指定角度 |
| `Compass.Create(compass, ...)` | 创建圆规（入场） |
| `Compass.Transform(compass, ...)` | 变换圆规（使用 `Transform` 线性插值） |
| `Compass.Set(compass, ...)` | 变换圆规（自定义插值，不依赖 `Transform`） |
| `Compass.Put(compass, ...)` | 先平移+缩放，再旋转（分步，更自然） |
| `Compass.DrawArc(compass, arc, ...)` | 绘制圆弧，支持 `transform` / `set` / `put` 三种对齐模式 |
| `Compass.PutAway(compass, ...)` | 收起圆规（离场） |
| `Compass.PrepareEntrance(compass, ...)` | 准备入场（通常配合 `Create` 使用，预置初始状态） |

---

## Ruler 功能

| 方法 | 简述 |
|------|------|
| `Ruler.Move(ruler, target, ...)` | 移动尺子基准点（整体平移） |
| `Ruler.Rotate(ruler, angle, ...)` | 旋转尺子一定角度 |
| `Ruler.RotateTo(ruler, angle, ...)` | 旋转尺子到指定角度 |
| `Ruler.Create(ruler, ...)` | 创建尺子（入场） |
| `Ruler.Transform(ruler, ...)` | 变换尺子位置、角度、大小 |
| `Ruler.SetToLine(ruler, line, ...)` | 将尺子对齐到线段（一步到位，自定义插值） |
| `Ruler.PutToLine(ruler, line, ...)` | 将尺子对齐到线段（先平移后旋转，分步） |
| `Ruler.DrawLine(ruler, line, ...)` | 使用尺子画线，支持 `transform` / `set` / `put` 三种对齐模式 |

### 目前状态：
因为上学憋了大半年才搞出来，测试很少我也不知道啥时候会有Bug\
目前停留在能用，但不太好的状态，代码注释很少，后面会慢慢添加\
圆规的样式也是看着究竟数学的视频整出来的，所以会和他的风格比较像，但动画逻辑有些不同，实现方法也不太一样