from manim import Rotate, Line
from numpy import deg2rad, rad2deg

from ..core import Compass


class RotateCompassTo(Rotate):
    """
    绕针尖旋转圆规，旋转 * 到 * 指定度数。
    Args:
        compass          目标圆规
        angle_degree     目标角度的度数
        run_time         播放时间
        **kwargs
    """

    def __init__(
            self,
            compass: Compass,
            angle_degree: float | int,
            run_time: float | int = 0.5,
            **kwargs
    ):
        angle = angle_degree - rad2deg(Line(compass.niddle, compass.pen).get_angle())
        super().__init__(
            compass,
            deg2rad(angle),
            about_point=compass.niddle.get_center(),
            run_time=run_time,
            **kwargs
        )
        self.compass = compass
