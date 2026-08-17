from manim import Animation, Dot
from numpy import array
from ..core import Compass

class SetCompassTo(Animation):
    """
    变换圆规到指定位置，大小和方向，但是不使用 manim 的 transform ，某些情况下更自然
    Args:
        compass     目标圆规
        needle      针尖位置
        pen         笔尖位置
        run_time    播放时间
        **kwargs
    """
    # TODO 增加对 radius 参数变换的支持
    
    def __init__(
        self,
        compass: Compass,
        needle: Dot | array = None,
        pen: Dot | array = None,
        run_time: float | int = 0.5,
        **kwargs
    ):
        self.compass = compass

        def get_pos(obj):
            if isinstance(obj, Dot):
                return obj.get_center()
            return array(obj)
        self.start_a = compass.needle.get_center()
        self.start_b = compass.pen.get_center()
        self.end_a = get_pos(needle) if needle is not None else self.start_a
        self.end_b = get_pos(pen) if pen is not None else self.start_b
        self.move_a = needle is not None
        self.move_b = pen is not None
        super().__init__(compass, run_time=run_time, **kwargs)

    def interpolate(self, alpha):
        if self.move_a:
            pos_a = self.start_a + alpha * (self.end_a - self.start_a)
            self.compass.needle.move_to(pos_a)
        if self.move_b:
            pos_b = self.start_b + alpha * (self.end_b - self.start_b)
            self.compass.pen.move_to(pos_b)
        self.compass.update_objects()

    def clean_up_from_scene(self, scene):
        super().clean_up_from_scene(scene)