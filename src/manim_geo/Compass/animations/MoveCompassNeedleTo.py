from manim import Transform, Dot
from numpy import array
from ..core import Compass

class MoveCompassNeedleTo(Transform):
    """
    移动圆规使 * 针尖 * 到达目标位置。
    Args:
        compass     目标圆规
        target      圆规 * 针尖 * 的目标位置
        run_time    播放时间
        **kwargs
    """
    # TODO 不使用 transform ，使用shift

    def __init__(
            self,
            compass: Compass,
            target: Dot | array,
            run_time: float | int = 0.5,
            **kwargs
    ):
        if isinstance(target, Dot):
            target_pos = target.get_center()
        else:
            target_pos = array(target)
        shift = target_pos - compass.needle.get_center()
        target_compass = compass.copy()
        target_compass.shift(shift)
        super().__init__(compass, target_compass, run_time=run_time, **kwargs)
        self.compass = compass