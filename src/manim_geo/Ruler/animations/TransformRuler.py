from manim import Transform , Dot
from ..core import Ruler

class TransformRuler(Transform):
    """
    变换尺子到指定位置，角度，大小，使用 manim 的 transform
    Args:
        ruler     目标圆规
        base        尺子位置
        theta       尺子角度
        size        尺子长度（自动计算尺子宽度）
        run_time    播放时间
        **kwargs
    """

    def __init__(
            self,
            ruler: Ruler,
            base: Dot,
            theta: int | float,
            size: int | float,
            run_time: float | int = 0.5,
            **kwargs
    ):
        old = ruler.copy()
        ruler.update_params(
            base = base,
            theta = theta,
            size = size,
        )
        ruler.update_objects()
        new = ruler.copy()
        for ruler_sub, old_sub in zip(ruler, old):
            ruler_sub.become(old_sub)
        super().__init__(ruler, new, run_time=run_time, **kwargs)