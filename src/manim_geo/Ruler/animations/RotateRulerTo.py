from manim import Rotate
from numpy import deg2rad

from ..core import Ruler


class RotateRulerTo(Rotate):
    """
    绕基准点旋转尺子，旋转 * 到 * 指定度数。
    Args:
        ruler         目标尺子
        angle_degree  旋转的度数
        run_time      播放时间
        **kwargs
    """

    def __init__(
            self,
            ruler: Ruler,
            angle_degree: float | int,
            run_time: float | int = 0.5,
            **kwargs
    ):
        angle = angle_degree - ruler.theta
        super().__init__(
            ruler,
            deg2rad(angle),
            about_point=ruler.base.get_center(),
            run_time=run_time,
            **kwargs
        )
        self.ruler = ruler
        self.angle_degree = angle_degree

    def clean_up_from_scene(self, scene):
        super().clean_up_from_scene(scene)
        self.ruler.theta = self.angle_degree
