from manim import Animation, Line
import numpy as np
from ..core import Ruler

class SetRulerToLine(Animation):
    """
    将尺子对齐到一条直线：同时移动基准点到直线中点、旋转到直线角度、并可改变大小。
    不使用 Transform，而是通过 interpolate 手动插值所有属性。
    Args:
        ruler: Ruler 实例
        line: 目标 Line 对象
        size: 目标大小，若为 None 则保持不变
        run_time: 动画播放时间
        **kwargs: 其他参数
    """
    # TODO 增加对 size 参数变换的支持

    def __init__(
        self,
        ruler: Ruler,
        line: Line,
        size: float | int | None = None,
        run_time: float | int = 0.5,
        **kwargs
    ):
        self.ruler = ruler
        self.line = line
        self.target_size = size if size is not None else ruler.size
        self.start_base = ruler.base.get_center()
        self.start_theta = ruler.theta
        self.start_size = ruler.size
        self.target_base = line.get_center()
        self.target_theta = line.get_angle() * 180 / np.pi
        super().__init__(ruler, run_time=run_time, **kwargs)

    def interpolate(self, alpha):
        pos = self.start_base + alpha * (self.target_base - self.start_base)
        self.ruler.base.move_to(pos)
        theta = self.start_theta + alpha * (self.target_theta - self.start_theta)
        self.ruler.theta = theta
        size = self.start_size + alpha * (self.target_size - self.start_size)
        self.ruler.size = size
        self.ruler.update_objects()

    def clean_up_from_scene(self, scene):
        self.ruler.base.move_to(self.target_base)
        self.ruler.theta = self.target_theta
        if self.target_size is not None:
            self.ruler.size = self.target_size
        self.ruler.update_objects()
        super().clean_up_from_scene(scene)