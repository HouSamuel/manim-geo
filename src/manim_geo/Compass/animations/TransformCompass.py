from manim import Transform, Dot
from numpy import array
from ..core import Compass

class TransformCompass(Transform):
    """
    变换圆规到指定位置，大小和方向，使用 manim 的 transform
    Args:
        compass     目标圆规
        needle      针尖位置
        pen         笔尖位置
        radius      圆规腿长
        direction   圆规方向
        run_time    播放时间
        **kwargs
    """

    def __init__(
            self,
            compass: Compass,
            needle: Dot | array = None,
            pen: Dot | array = None,
            radius: int | float = None,
            direction: array = None,
            run_time: float | int = 0.5,
            **kwargs
    ):
        old = compass.copy() # 保存旧的圆规
        compass.update_params(
            a = needle,
            b = pen,
            radius = radius,
            direction = direction,
        )
        compass.update_objects()
        new = compass.copy() # 新的圆规
        # 先把圆规恢复成旧的样子
        for compass_sub, old_sub in zip(compass, old):
            compass_sub.become(old_sub)
        # 旧圆规变成新圆规
        super().__init__(compass, new, run_time=run_time, **kwargs)