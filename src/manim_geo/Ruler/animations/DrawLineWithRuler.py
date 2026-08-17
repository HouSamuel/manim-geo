from manim import AnimationGroup, Dot, GRAY, FadeIn, FadeOut, Create, ApplyMethod, Line
from .SlideRulerToLine import SlideRulerToLine
from .SetRulerToLine import SetRulerToLine
from ..core import Ruler

class DrawLineWithRuler(AnimationGroup):
    """
    使用尺子画一个线段
    里面使用的 SlideRulerToLine 或者 SetRulerToLine
    不理解的可以先试试，感觉一下，各有好处
    关于这两个模式，可以跳转到这对应的类查看详细解释
    Args:
        ruler       目标尺子
        line        目标线段
        mode        移动尺子到线段的模式，slide_to或者set_to，对应 SlideRulerToLine 或者 SetRulerToLine 这两个类
        move_time   slide_to模式的移动动画播放时间，set_to模式的移动+旋转总时间
        rotate_time slide_to模式的旋转动画播放时间
        draw_time   线段创建动画的播放时间
        fade_time   控制代表笔的点的点，淡入淡出动画的时间
        run_time    播放时间
        **kwargs
    """
    # TODO 增加对 TransformRuler 模式的支持

    def __init__(
        self,
        ruler:Ruler,
        line:Line,
        mode:str ="slide_to",
        move_time:float | int=0.5,
        rotate_time:float | int=0.5,
        draw_time: float | int=0.5,
        fade_time:float | int=0.2,
        **kwargs
    ):
        if mode == "slide_to":
            align_anim = SlideRulerToLine(ruler, line, move_time=move_time, rotate_time=rotate_time)
        elif mode == "set_to":
            align_anim = SetRulerToLine(ruler, line, run_time=move_time)
        else:
            raise ValueError("mode must be 'slide_to' or 'set_to'")
        op = 0.8
        pen_dot_fadein = Dot(
            radius=ruler.size/100,
            color=GRAY,
            fill_opacity=op,
            stroke_opacity=0
        ).move_to(line.get_start())

        pen_dot_fadeout = Dot(
            radius=ruler.size/100,
            color=GRAY,
            fill_opacity=op,
            stroke_opacity=0
        ).move_to(line.get_end())

        pen_dot = Dot(
            radius=ruler.size/100,
            color=GRAY,
            fill_opacity=op,
            stroke_opacity=0
        ).move_to(line.get_start())

        # 这里使用了非常诡异的代码，因为我发现正常写总是有问题，建议大家最好别动，现在能跑就行，我也不知道为什么能跑，简单代码也不知道为什么效果不对
        ani = AnimationGroup(
            pen_dot_fadein.animate(run_time=0).set_opacity(0),
            pen_dot_fadeout.animate(run_time=0).set_opacity(0),
            pen_dot.animate(run_time=0).set_opacity(0),
            align_anim,
            FadeIn(pen_dot_fadein, run_time=fade_time),
            pen_dot_fadein.animate(run_time=0).set_opacity(0),
            AnimationGroup(Create(line, run_time=draw_time), ApplyMethod(pen_dot.move_to, line.get_end(), run_time=draw_time)),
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