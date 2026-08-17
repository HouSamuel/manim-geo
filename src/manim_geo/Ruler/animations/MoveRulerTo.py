from manim import Transform, Dot
from numpy import array
from ..core import Ruler

class MoveRulerTo(Transform):
    """
    移动尺子使到达目标位置。
    Args:
        ruler       目标尺子
        target      尺子的目标位置
        run_time    播放时间
        **kwargs
    """
    # TODO 不使用 transform ，使用shift

    def __init__(
            self,
            ruler: Ruler,
            target: Dot | array,
            run_time: float | int = 0.5,
            **kwargs
    ):
        if isinstance(target, Dot):
            target_pos = target.get_center()
        else:
            target_pos = array(target)
        shift = target_pos - ruler.base.get_center()
        target_ruler = ruler.copy()
        target_ruler.shift(shift)
        super().__init__(ruler, target_ruler, run_time=run_time, **kwargs)
        self.ruler = ruler