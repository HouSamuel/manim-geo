from manim import Animation, RIGHT, LEFT, UP, DOWN
from numpy import array, array_equal

from ..core import Compass


class PrepCompassEntrance(Animation):
    """
    瞬移到屏幕外（无动画），为后续入场做准备。
    Args:
        compass     目标圆规
        direction   圆规移动至屏幕的那个方向
        **kwargs
    """

    def __init__(self,
                 compass: Compass,
                 direction: array = RIGHT,
                 **kwargs,
                 ):
        super().__init__(compass, **kwargs)
        self.compass = compass
        self.direction = direction

    def begin(self):
        pass

    def interpolate(self, alpha ):
        # 在 alpha=1 时执行一次
        if alpha == 1:
            from manim import config
            center = self.compass.get_center()
            width = self.compass.get_width()
            height = self.compass.get_height()
            dx, dy = 0, 0
            if array_equal(self.direction, RIGHT):
                dx = config.frame_x_radius + width / 2 + 1 - center[0]
            elif array_equal(self.direction, LEFT):
                dx = -config.frame_x_radius - width / 2 - 1 - center[0]
            elif array_equal(self.direction, UP):
                dy = config.frame_y_radius + height / 2 + 1 - center[1]
            elif array_equal(self.direction, DOWN):
                dy = -config.frame_y_radius - height / 2 - 1 - center[1]
            self.compass.shift(array([dx, dy, 0]))
            self.compass.update_objects()

    def clean_up_from_scene(self, scene):
        super().clean_up_from_scene(scene)
        if self.compass not in scene.mobjects:
            scene.add(self.compass)
