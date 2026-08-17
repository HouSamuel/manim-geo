from manim import *
import numpy as np
from manim_geo import *
from manim_geo.Ruler.animations.TransformRuler import TransformRuler


class MyScene(Scene):
    def construct(self):
        O = Dot(np.array([0,0,0]), color=BLUE)
        A = Dot(np.array([-2,0,0]), color=BLUE)
        B = Dot(np.array([2,0,0]), color=BLUE)
        self.play(Create(O), Create(A), Create(B))
        r = Ruler(O, 0, 10)
        self.play(CreateRuler(r))
        self.play(TransformRuler(r, A, 30, 5))
        line = Line(A, B)
        self.play(DrawLineWithRuler(
            r,
            line,
            mode="set_to",
            move_time=0.6,
            rotate_time=0.6,
            draw_time=1,
            fade_time=1,
        ))
        self.wait()