from manim import Succession, AnimationGroup, Rotate, Create, NORMAL, Arc

from .PutCompass import PutCompass
from .SetCompass import SetCompass
from .TransformCompass import TransformCompass


class DrawArcWithCompass(Succession):
    """
    驱动圆规绘制一条圆弧。
    Args:
        compass         目标圆规
        arc             要绘制的 Arc 对象
        move_time       移动到起始姿态的动画时间（秒）
        draw_time       画弧动画的时间（秒）
        mode            移动模式，可选 'transform', 'set', 'put'，默认 'transform'
        put_rotate_time  mode='put' 时有效，表示 PutCompass 旋转阶段的时间，若为 None 则默认等于 move_time
        **kwargs
    """

    def __init__(
            self,
            compass,
            arc: Arc,
            move_time: float | int = 0.5,
            draw_time: float | int = 0.5,
            mode: str = 'transform',
            put_rotate_time: float | int = None,
            **kwargs
    ):
        center = arc.get_arc_center()
        start_point = arc.point_from_proportion(0)
        radius = arc.radius
        if mode == 'transform':
            move_anim = TransformCompass(
                compass,
                niddle=center,
                pen=start_point,
                radius=radius,
                direction=NORMAL,
                run_time=move_time,
                **kwargs
            )
        elif mode == 'set':
            move_anim = SetCompass(
                compass,
                niddle=center,
                pen=start_point,
                radius=radius,
                run_time=move_time,
                **kwargs
            )
        elif mode == 'put':
            if put_rotate_time is None:
                put_rotate_time = move_time
            move_anim = PutCompass(
                compass,
                niddle=center,
                pen=start_point,
                radius=radius,
                move_time=move_time,
                rotate_time=put_rotate_time,
                **kwargs
            )
        else:
            raise ValueError(f"Unsupported mode: {mode}")
        rotate_anim = Rotate(
            compass,
            arc.angle,
            about_point=center,
            run_time=draw_time
        )
        create_arc = Create(arc, run_time=draw_time)
        draw_anim = AnimationGroup(rotate_anim, create_arc, lag_ratio=0)
        super().__init__(move_anim, draw_anim, **kwargs)
