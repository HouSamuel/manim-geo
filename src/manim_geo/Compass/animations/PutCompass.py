import numpy as np
from manim import Succession, Dot, Rotate

from .TransformCompass import TransformCompass
from ..core import Compass


class PutCompass(Succession):
    """
    变换圆规到指定位置，大小和方向，先移动+变换大小，再旋转到指定位置，某些情况下更自然
    Args:
        compass     目标圆规
        niddle      针尖位置
        pen         笔尖位置
        radius      目标圆规腿长度
        move_time   移动时间
        rotate_time 旋转时间
        **kwargs
    """

    def __init__(
            self,
            compass: Compass,
            niddle: Dot | np.ndarray = None,
            pen: Dot | np.ndarray = None,
            radius: float | int = None,
            move_time: float | int = 0.5,
            rotate_time: float | int = 0.5,
            **kwargs
    ):
        # 看不懂，叫ai写的，数学知识看不懂了
        def get_pos(obj):
            if isinstance(obj, Dot):
                return obj.get_center()
            return np.array(obj)

        current_niddle = get_pos(compass.niddle)
        current_pen = get_pos(compass.pen)
        current_radius = compass.radius
        target_niddle = get_pos(niddle) if niddle is not None else current_niddle
        target_pen = get_pos(pen) if pen is not None else current_pen
        target_radius = radius if radius is not None else current_radius
        direction_vec = current_pen - current_niddle
        norm = np.linalg.norm(direction_vec)
        if norm == 0:
            direction_vec = np.array([1, 0, 0])
            norm = 1.0
        direction_unit = direction_vec / norm
        pen_step1 = target_niddle + direction_unit * target_radius
        move_anim = TransformCompass(
            compass,
            niddle=target_niddle,
            pen=pen_step1,
            radius=target_radius,
            direction=None,
            run_time=move_time,
            **kwargs
        )
        vec1 = pen_step1 - target_niddle
        vec2 = target_pen - target_niddle
        ang1 = np.arctan2(vec1[1], vec1[0])
        ang2 = np.arctan2(vec2[1], vec2[0])
        angle = ang2 - ang1
        rotate_anim = Rotate(
            compass,
            angle,
            about_point=target_niddle,
            run_time=rotate_time,
            **kwargs
        )
        super().__init__(move_anim, rotate_anim, **kwargs)
