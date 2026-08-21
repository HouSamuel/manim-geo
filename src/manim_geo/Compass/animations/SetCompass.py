from manim import Animation, Dot
from numpy import array

from ..core import Compass


class SetCompass(Animation):
    """
    变换圆规到指定位置，大小和方向，但是不使用 manim 的 transform ，某些情况下更自然
    Args:
        compass     目标圆规
        niddle      针尖位置
        pen         笔尖位置
        radius      目标圆规腿长度
        run_time    播放时间
        **kwargs
    """

    def __init__(
            self,
            compass: Compass,
            niddle: Dot | array = None,
            pen: Dot | array = None,
            radius: float | int = None,
            run_time: float | int = 0.5,
            **kwargs
    ):
        self.compass = compass

        def get_pos(obj):
            if isinstance(obj, Dot):
                return obj.get_center()
            return array(obj)

        self.start_a = compass.niddle.get_center()
        self.start_b = compass.pen.get_center()
        self.end_a = get_pos(niddle) if niddle is not None else self.start_a
        self.end_b = get_pos(pen) if pen is not None else self.start_b
        self.move_a = niddle is not None
        self.move_b = pen is not None
        self.old_radius = self.compass.radius
        if radius is not None:
            self.end_radius = radius
            self.radius_change = True
        else:
            self.end_radius = self.compass.radius
            self.radius_change = False
        super().__init__(compass, run_time=run_time, **kwargs)

    def interpolate(self, alpha):
        alpha = self.rate_func(alpha)
        if self.move_a:
            pos_a = self.start_a + alpha * (self.end_a - self.start_a)
            self.compass.niddle.move_to(pos_a)
        if self.move_b:
            pos_b = self.start_b + alpha * (self.end_b - self.start_b)
            self.compass.pen.move_to(pos_b)
        if self.radius_change:
            current_radius = self.old_radius + alpha * self.radius_change
            self.compass.radius = current_radius
        self.compass.update_objects()
