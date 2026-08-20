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
播放动画使用`self.play(CreateCompass(cp, run_time=0.5))`

---

## 函数快速查询
#### 圆规 Compass
| 功能 | 函数                  |
|---|---------------------|
| 创建圆规对象 | `Compass.__init__`  |
| 播放圆规出现动画 | `CreateCompass`     |
| 移动圆规针尖到目标点 | `MoveCompassNeedleTo` |
| 移动圆规笔尖到目标点 | `MoveCompassPenTo`  |
| 绕针尖旋转圆规（增加指定角度） | `RotateCompassFor`  |
| 绕针尖旋转圆规（转到目标角度） | `RotateCompassTo`   |
| 使用Transform方式变换圆规位置/大小/方向 | `TransformCompass`  |
| 手动插值变换圆规（不使用Transform） | `SetCompassTo`      |
| 使用圆规绘制一段圆弧 | `DrawArcWithCompass` |
| 将圆规预先放到屏幕外，等待入场 | `PrepCompassEntrance` |
| 将圆规移出屏幕收起 | `PutAwayCompass`    |

#### 尺子 Ruler
| 功能 | 函数               |
|---|------------------|
| 创建尺子对象 | `Ruler`          |
| 播放尺子出现动画 | `CreateRuler`    |
| 移动尺子基准点到目标位置 | `MoveRulerTo`    |
| 绕基准点旋转尺子（增加指定角度） | `RotateRulerFor` |
| 绕基准点旋转尺子（转到目标角度） | `RotateRulerTo`  |
| 使用Transform变换尺子位置/角度/大小 | `TransformRuler` |
| 先移动再旋转，把尺子对齐到线段 | `SlideRulerToLine` |
| 同时移动+旋转+缩放，对齐尺子到线段 | `SetRulerToLine` |
| 使用尺子绘制一条线段 | `DrawLineWithRuler` |

---

## 详细参数设置
提示：**无需频繁查阅下方参数表格** ！！！\
库包含了文档字符串，在IDE中把鼠标悬浮在函数还是那个也能看到相同的东西\
这里只是复制了一遍\
注：这部分不包含内部使用的函数和方法

### 1.`Compass` 圆规

- 1.1 `__init__`
    - 创建一个圆规
    - `src/manim_geo/Compass/core.py`
    - Args:
```text
a: Dot | np.ndarray       针尖位置
b: Dot | np.ndarray       笔尖位置
radius: int | float       圆规腿长
direction: np.ndarray     头部朝向
**kwargs
```

- 1.2 `MoveCompassNeedleTo`
    - 移动圆规使 * 针尖 * 到达目标位置
    - `src/manim_geo/Compass/animations/MoveCompassNeedleTo.py`
    - Args:
```text
compass: Compass         目标圆规
target: Dot | array      圆规 * 针尖 * 的目标位置
run_time: float | int    播放时间
**kwargs
```

- 1.3 `MoveCompassPenTo`
    - 移动圆规使 * 笔尖 * 到达目标位置
    - `src/manim_geo/Compass/animations/MoveCompassPenTo.py`
    - Args:
```text
compass: Compass         目标圆规
target: Dot | array      圆规 * 笔尖 * 的目标位置
run_time: float | int    播放时间
**kwargs
```

- 1.4 `RotateCompassFor`
    - 绕针尖旋转圆规，旋转指定度数
    - `src/manim_geo/Compass/animations/RotateCompassFor.py`
    - Args:
```text
compass: Compass          目标圆规
angle_degree: float | int 旋转的度数
run_time: float | int     播放时间
**kwargs
```

- 1.5 `RotateCompassTo`
    - 绕针尖旋转圆规，旋转 * 到 * 指定度数
    - `src/manim_geo/Compass/animations/RotateCompassTo.py`
    - Args:
```text
compass: Compass          目标圆规
angle_degree: float | int 目标角度的度数
run_time: float | int     播放时间
**kwargs
```

- 1.6 `CreateCompass`
    - 播放创建圆规的动画
    - `src/manim_geo/Compass/animations/CreateCompass.py`
    - Args:
```text
compass: Compass         目标圆规
run_time: float | int    播放时间
**kwargs
```

- 1.7 `TransformCompass`
    - 变换圆规到指定位置，大小和方向，使用 manim 的 transform
    - `src/manim_geo/Compass/animations/TransformCompass.py`
    - Args:
```text
compass: Compass           目标圆规
needle: Dot | array | None 针尖位置
pen: Dot | array | None    笔尖位置
radius: int | float | None 圆规腿长
direction: array | None    圆规方向
run_time: float | int      播放时间
**kwargs
```

- 1.8 `SetCompassTo`
    - 变换圆规到指定位置，大小和方向，但是不使用 manim 的 transform，某些情况下更自然
    - `src/manim_geo/Compass/animations/SetCompassTo.py`
    - Args:
```text
compass: Compass           目标圆规
needle: Dot | array | None 针尖位置
pen: Dot | array | None    笔尖位置
run_time: float | int      播放时间
**kwargs
```

- 1.9 `DrawArcWithCompass`
    - 驱动圆规绘制一条圆弧
    - `src/manim_geo/Compass/animations/DrawArcWithCompass.py`
    - Args:
```text
compass: Compass         目标圆规
arc: Arc                 目标圆弧
move_time: float | int   移动动画的播放时间
draw_time: float | int   画圆弧动画的播放时间
**kwargs
```

- 1.10 `PutAwayCompass`
    - 将圆规移出屏幕并隐藏（右/左/上/下）
    - `src/manim_geo/Compass/animations/PutAwayCompass.py`
    - Args:
```text
compass: Compass         目标圆规
direction: array         圆规移动至屏幕的那个方向
run_time: float | int    播放时间
**kwargs
```

- 1.11 `PrepCompassEntrance`
    - 瞬移到屏幕外（无动画），为后续入场做准备
    - `src/manim_geo/Compass/animations/PrepCompassEntrance.py`
    - Args:
```text
compass: Compass     目标圆规
direction: array     圆规移动至屏幕的那个方向
**kwargs
```

---

### 2. `Ruler` 尺子

- 2.1 `__init__`
    - 描述：初始化尺子对象
    - 路径：`src/manim_geo/Ruler/core.py`
    - 参数：
```text
base: Dot | np.ndarray    基准点
theta: int | float        角度(度数)
size: int | float         尺子大小
```

- 2.2 `MoveRulerTo`
    - 描述：移动尺子使到达目标位置
    - 路径：`src/manim_geo/Ruler/animations/MoveRulerTo.py`
    - 参数：
```text
ruler: Ruler          目标尺子
target: Dot | array   尺子的目标位置
run_time: float | int 播放时间
**kwargs
```

- 2.3 `RotateRulerFor`
    - 描述：绕基准点旋转尺子，旋转指定度数
    - 路径：`src/manim_geo/Ruler/animations/RotateRulerFor.py`
    - 参数：
```text
ruler: Ruler              目标尺子
angle_degree: float | int 旋转的度数
run_time: float | int     播放时间
**kwargs
```

- 2.4 `RotateRulerTo`
    - 描述：绕基准点旋转尺子，旋转到指定度数
    - 路径：`src/manim_geo/Ruler/animations/RotateRulerTo.py`
    - 参数：
```text
ruler: Ruler              目标尺子
angle_degree: float | int 目标角度的度数
run_time: float | int     播放时间
**kwargs
```

- 2.5 `CreateRuler`
    - 描述：播放创建尺子的动画
    - 路径：`src/manim_geo/Ruler/animations/CreateRuler.py`
    - 参数：
```text
ruler: Ruler         目标尺子
run_time: float | int 播放时间
**kwargs
```

- 2.6 `TransformRuler`
    - 描述：变换尺子到指定位置，角度，大小，使用 manim 的 transform
    - 路径：`src/manim_geo/Ruler/animations/TransformRuler.py`
    - 参数：
```text
ruler: Ruler         目标尺子
base: Dot            尺子基准点
theta: int | float   尺子角度
size: int | float    尺子长度
run_time: float | int 播放时间
**kwargs
```

- 2.7 `SlideRulerToLine`
    - 描述：将尺子对齐到一条直线：先将基准点移动到直线中点，再旋转到直线的角度
    - 路径：`src/manim_geo/Ruler/animations/SlideRulerToLine.py`
    - 参数：
```text
ruler: Ruler                Ruler实例
line: Line                  目标Line对象
move_time: float | int      移动到中点的动画时间
rotate_time: float | int    旋转到目标角度的动画时间
**kwargs
```

- 2.8 `SetRulerToLine`
    - 描述：将尺子对齐到一条直线：同时移动基准点到直线中点、旋转到直线角度、并可改变大小，不使用Transform
    - 路径：`src/manim_geo/Ruler/animations/SetRulerToLine.py`
    - 参数：
```text
ruler: Ruler                Ruler实例
line: Line                  目标Line对象
size: float | int | None    目标大小，None则保持不变
run_time: float | int       动画播放时间
**kwargs
```

- 2.9 `DrawLineWithRuler`
    - 描述：使用尺子画一个线段
    - 路径：`src/manim_geo/Ruler/animations/DrawLineWithRuler.py`
    - 参数：
```text
ruler: Ruler                目标尺子
line: Line                  目标线段
mode: str                   移动模式 slide_to / set_to
move_time: float | int      slide_to模式移动时间，set_to模式总时间
rotate_time: float | int    slide_to模式旋转动画播放时间
draw_time: float | int      线段创建动画播放时间
fade_time: float | int      笔点淡入淡出时间
**kwargs
```

---

### 目前状态：
因为上学憋了大半年才搞出来，测试很少我也不知道啥时候会有Bug\
遗留下来大量 TODO ，目前停留在能用，但不太好的状态，代码注释很少，后面会慢慢添加\
圆规的样式也是看着究竟数学的视频整出来的，所以会和他的风格比较像，但动画逻辑有些不同，实现方法也不太一样
