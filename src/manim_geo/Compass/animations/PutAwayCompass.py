from manim import Transform, RIGHT, LEFT, UP, DOWN, NORMAL
from numpy import array, array_equal

from ..core import Compass


class PutAwayCompass(Transform):
    """
    将圆规移出屏幕并隐藏（右/左/上/下）。
    Args:
        compass     目标圆规
        direction   圆规移动至屏幕的那个方向
        run_time    播放时间
        **kwargs
    """

    # TODO 需要一个方式收纳圆规到屏幕边缘，而不是直接移除

    def __init__(
            self,
            compass: Compass,
            direction: array_equal = RIGHT,
            run_time: float | int = 0.5,
            **kwargs
    ):
        from manim import config
        center = compass.get_center()
        width = compass.get_width()
        height = compass.get_height()
        dx, dy = 0, 0
        if array_equal(direction, RIGHT):
            dx = config.frame_x_radius + width / 2 + 1 - center[0]
        elif array_equal(direction, LEFT):
            dx = -config.frame_x_radius - width / 2 - 1 - center[0]
        elif array_equal(direction, UP):
            dy = config.frame_y_radius + height / 2 + 1 - center[1]
        elif array_equal(direction, DOWN):
            dy = -config.frame_y_radius - height / 2 - 1 - center[1]
        target = compass.copy()
        target.shift(array([dx, dy, 0]))
        target.update_params(
            a=target.niddle.get_center(),
            b=target.niddle.get_center() + direction * 0.1,
            radius=compass.radius,
            direction=NORMAL if array_equal(direction, RIGHT) else LEFT
        )
        target.update_objects()

        super().__init__(compass, target, run_time=run_time, **kwargs)
        self.compass = compass

    def clean_up_from_scene(self, scene):
        super().clean_up_from_scene(scene)
        scene.remove(self.compass)
