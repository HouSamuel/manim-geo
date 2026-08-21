from manim import Succession, Rotate, Line
from numpy import deg2rad, rad2deg

from .TransformRuler import TransformRuler
from ..core import Ruler


class PutRulerToLine(Succession):
    """
    将尺子对齐到一条直线：先将基准点移动到直线中点，再旋转到直线的角度。
    Args:
        ruler: BetterRuler 实例
        line: 目标 Line 对象
        size：目标尺子的大小
        move_time: 移动到中点的动画时间
        rotate_time: 旋转到目标角度的动画时间
        **kwargs: 其他参数
    """

    def __init__(
            self,
            ruler: Ruler,
            line: Line,
            size: float | int = None,
            move_time: float | int = 0.5,
            rotate_time: float | int = 0.5,
            **kwargs
    ):
        target_base = line.get_center()
        target_size = size if size is not None else ruler.size
        move_anim = TransformRuler(ruler, target_base, theta=ruler.theta, size=target_size, run_time=move_time)
        angle_diff = line.get_angle() - deg2rad(ruler.theta)
        rotate_anim = Rotate(ruler, angle_diff, about_point=line.get_center(), run_time=rotate_time)
        self.ruler = ruler
        ruler.theta = rad2deg(line.get_angle())
        super().__init__(move_anim, rotate_anim, **kwargs)
