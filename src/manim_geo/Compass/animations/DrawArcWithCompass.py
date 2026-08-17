from manim import Succession, AnimationGroup, Rotate, Create, NORMAL, Arc
from .TransformCompass import TransformCompass

class DrawArcWithCompass(Succession):
    """
    驱动圆规绘制一条圆弧。
    Args:
        compass     目标圆规
        arc         目标圆弧
        move_time   移动动画的播放时间
        draw_time   画圆弧动画的播放时间
        **kwargs
    """
    # TODO 添加 SetCompassTo 的移动方式的支持
    # TODO 添加 TransformCompass 移动方式的支持

    def __init__(
        self,
        compass,
        arc: Arc,
        move_time: float | int = 0.5,
        draw_time: float | int = 0.5,
        **kwargs
    ):
        move_anim = TransformCompass(
            compass,
            needle=arc.get_arc_center(),
            pen=arc.point_from_proportion(0),
            radius=arc.radius,
            direction=NORMAL,
            run_time=move_time,
            **kwargs
        )
        rotate_anim = Rotate(
            compass,
            arc.angle,
            about_point=arc.get_arc_center(),
            run_time=draw_time
        )
        create_arc = Create(arc, run_time=draw_time)
        draw_anim = AnimationGroup(rotate_anim, create_arc, lag_ratio=0)
        super().__init__(move_anim, draw_anim, **kwargs)