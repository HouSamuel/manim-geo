from manim import AnimationGroup, Dot, GRAY, FadeIn, FadeOut, Create, ApplyMethod, Line

from .PutRulerToLine import PutRulerToLine
from .SetRulerToLine import SetRulerToLine
from .TransformRuler import TransformRuler
from ..core import Ruler


class DrawLineWithRuler(AnimationGroup):
    """
    使用尺子画一个线段
    Args:
        ruler       目标尺子
        line        目标线段
        mode        模式，可选 'transform', 'set', 'put'，默认为空字符串
        move_time   移动动画时间（对于 put 模式为平移阶段时间）
        rotate_time put 模式下的旋转阶段时间（仅在 mode='put' 时有效）
        draw_time   线段创建动画时间
        fade_time   笔点淡入淡出时间
        **kwargs
    """

    def __init__(
            self,
            ruler: Ruler,
            line: Line,
            mode: str = 'put',
            move_time: float | int = 0.5,
            rotate_time: float | int  = 0.5,
            draw_time: float | int  = 0.5,
            fade_time: float | int  = 0.2,
            **kwargs
    ):
        if mode == 'transform':
            align_anim = TransformRuler(
                ruler,
                base=line.get_start(),
                theta=line.get_angle(),
                size=ruler.size,
                run_time=move_time,
                **kwargs
            )
        elif mode == 'set':
            align_anim = SetRulerToLine(
                ruler,
                line,
                run_time=move_time,
                **kwargs
            )
        elif mode == 'put':
            align_anim = PutRulerToLine(
                ruler,
                line,
                move_time=move_time,
                rotate_time=rotate_time,
                **kwargs
            )
        else:
            raise ValueError("mode must be 'transform', 'set' or 'put'")
        op = 0.8
        pen_dot_fadein = Dot(
            radius=ruler.size / 100,
            color=GRAY,
            fill_opacity=op,
            stroke_opacity=0
        ).move_to(line.get_start())
        pen_dot_fadeout = Dot(
            radius=ruler.size / 100,
            color=GRAY,
            fill_opacity=op,
            stroke_opacity=0
        ).move_to(line.get_end())
        pen_dot = Dot(
            radius=ruler.size / 100,
            color=GRAY,
            fill_opacity=op,
            stroke_opacity=0
        ).move_to(line.get_start())
        ani = AnimationGroup(
            pen_dot_fadein.animate(run_time=0).set_opacity(0),
            pen_dot_fadeout.animate(run_time=0).set_opacity(0),
            pen_dot.animate(run_time=0).set_opacity(0),
            align_anim,
            FadeIn(pen_dot_fadein, run_time=fade_time),
            pen_dot_fadein.animate(run_time=0).set_opacity(0),
            AnimationGroup(
                Create(line, run_time=draw_time),
                ApplyMethod(pen_dot.move_to, line.get_end(), run_time=draw_time)
            ),
            pen_dot.animate(run_time=0).set_opacity(0),
            FadeOut(pen_dot_fadeout, run_time=fade_time),
            pen_dot_fadeout.animate(run_time=0).set_opacity(0),
            lag_ratio=1
        )
        super().__init__(ani, **kwargs)
        self.ruler = ruler
        self.pen_dot_fadein = pen_dot_fadein
        self.pen_dot_fadeout = pen_dot_fadeout
        self.pen_dot = pen_dot

    def clean_up_from_scene(self, scene):
        scene.remove(self.pen_dot, self.pen_dot_fadein, self.pen_dot_fadeout)
        super().clean_up_from_scene(scene)
