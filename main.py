from PIL.GifImagePlugin import get_interlace
from manim import *
import numpy as np
from manim_extensions import CircleInt
from manim_geo import *

class CompassAndRuler(MovingCameraScene):
    def construct(self):
        # ai写的小工具
        def arc_from_points(center: np.ndarray | Mobject,
                            start: np.ndarray | Mobject,
                            end: np.ndarray | Mobject,
                            clockwise: bool = False) -> Arc:
            """
            根据圆心、圆弧起点、圆弧终点构造 Arc 对象
            :param center: 圆心，坐标数组或Mobject(取get_center)
            :param start: 圆弧起点
            :param end: 圆弧终点
            :param clockwise: True 顺时针画弧；False 逆时针画弧（manim默认）
            :return: manim.Arc
            """
            # 统一转为坐标
            if isinstance(center, Mobject):
                c = center.get_center()
            else:
                c = np.array(center, dtype=float)

            if isinstance(start, Mobject):
                s_pt = start.get_center()
            else:
                s_pt = np.array(start, dtype=float)

            if isinstance(end, Mobject):
                e_pt = end.get_center()
            else:
                e_pt = np.array(end, dtype=float)
            # 向量：圆心指向起点、终点
            vec_s = s_pt - c
            vec_e = e_pt - c
            # 半径，以起点到圆心距离为准
            r = np.linalg.norm(vec_s)
            # 校验终点是否在圆上（允许微小误差）
            r_e = np.linalg.norm(vec_e)
            if not np.isclose(r, r_e, atol=1e-5):
                raise ValueError("终点不在该圆上，无法生成圆弧")
            # 计算极角 atan2(y,x)
            ang_start = np.arctan2(vec_s[1], vec_s[0])
            ang_end = np.arctan2(vec_e[1], vec_e[0])
            delta = ang_end - ang_start
            return Arc(
                radius=r,
                start_angle=ang_start,
                angle=delta,
                arc_center=c
            )

        self.camera.frame.save_state()
        self.camera.frame.scale(2.3)

        A = Dot(np.array([-4,0,0])) # 有用
        B = Dot(np.array([4,0,0])) # 有用
        a = Text("A").next_to(A, LEFT)
        b = Text("B").next_to(B, RIGHT)
        l_AB = Line(A, B) # 有用
        self.play(Create(A), Create(B), Create(a), Create(b))
        cp = Compass(a=[0,0,0], b=[1,0,0], radius=6, direction=NORMAL).move_to([-10,0,0])
        r = Ruler(base=Dot([0,-5,0]), theta=0, size=10)
        self.play(CreateCompass(cp),CreateRuler(r))
        self.play(DrawLineWithRuler(r, l_AB, mode = "slide_to", move_time=0.5, rotate_time=0, draw_time= 0.5, fade_time= 0.2,))
        self.play(TransformRuler(r, base=Dot([0,-5,0]), theta=0, size=16))

        arc_1 = Arc(8, np.deg2rad(-80), np.deg2rad(160), arc_center=A.get_center())
        arc_2 = Arc(8, np.deg2rad(-100), np.deg2rad(-160), arc_center=B.get_center())
        temp_1, temp_2 = CircleInt(Circle(8).move_to(A.get_center()), Circle(8).move_to(B.get_center()))
        t1 = Dot(temp_1)
        t2 = Dot(temp_2)
        l_t1t2 = Line(t1, t2)
        O = Dot(np.array([0,0,0])) # 有用
        o = Text("O").next_to(O, RIGHT).shift(DOWN * 0.6)
        arc_OA = Arc(4, start_angle=0, angle=2 * np.pi).move_to(O.get_center()) # 有用
        C = Dot(np.array([0,4,0])) # 有用
        c = Text("C").next_to(C, RIGHT).shift(DOWN * 0.6)
        self.play(DrawArcWithCompass(cp, arc_1))
        self.play(DrawArcWithCompass(cp, arc_2))
        self.play(TransformCompass(cp, needle=[-10,0,0], pen=[-9,0,0], radius=6, direction=NORMAL))
        self.play(Create(t1), Create(t2))
        self.play(DrawLineWithRuler(r, l_t1t2))
        self.play(TransformRuler(r, base=Dot([0, -5, 0]), theta=0, size=10))
        self.play(Create(O), Create(o))
        self.play(DrawArcWithCompass(cp, arc_OA, move_time=1, draw_time=1))
        self.play(TransformCompass(cp, needle=[-10,0,0], pen=[-9,0,0], radius=6, direction=NORMAL, run_time=1))
        self.play(Create(C), Create(c))
        self.play(FadeOut(arc_1), FadeOut(arc_2), FadeOut(t1), FadeOut(t2), FadeOut(l_t1t2))

        arc_1 = Arc(4, np.deg2rad(-80), np.deg2rad(160), arc_center=A.get_center())
        temp_1, temp_2 = CircleInt(Circle(4).move_to(A.get_center()), Circle(4).move_to(O.get_center()))
        t1 = Dot(temp_1)
        t2 = Dot(temp_2)
        l_t1t2 = Line(t1, t2)
        D = Dot(np.array([-2,0,0])) # 有用
        d = Text("D").next_to(D, RIGHT).shift(DOWN * 0.6)
        self.play(DrawArcWithCompass(cp, arc_1))
        self.play(TransformCompass(cp, needle=[-10, 0, 0], pen=[-9, 0, 0], radius=6, direction=NORMAL))
        self.play(Create(t1), Create(t2))
        self.play(DrawLineWithRuler(r, l_t1t2))
        self.play(TransformRuler(r, base=Dot([0, -5, 0]), theta=0, size=10))
        self.play(Create(D), Create(d))
        self.play(FadeOut(arc_1), FadeOut(t1), FadeOut(t2),FadeOut(l_t1t2))

        arc = Arc(2 * np.sqrt(5), np.deg2rad(80), np.deg2rad(-110), arc_center=D.get_center())
        E = Dot(np.array([2 * np.sqrt(5) - 2,0,0])) # 有用
        e = Text("E").next_to(E, RIGHT).shift(DOWN * 0.6)
        self.play(DrawArcWithCompass(cp, arc, move_time=1, draw_time=1))
        self.play(TransformCompass(cp, needle=[-10, 0, 0], pen=[-9, 0, 0], radius=6, direction=NORMAL))
        self.play(Create(E), Create(e))
        self.play(FadeOut(arc))

        l = np.linalg.norm(C.get_center() - E.get_center())
        F = Dot([np.cos(np.deg2rad(90 + 72 * 1)) * 4,np.sin(np.deg2rad(90 + 72 * 1)) * 4,0])
        f = Text("F").next_to(F)
        G = Dot([np.cos(np.deg2rad(90 + 72 * 2)) * 4, np.sin(np.deg2rad(90 + 72 * 2)) * 4, 0])
        g = Text("G").next_to(G)
        H = Dot([np.cos(np.deg2rad(90 + 72 * 3)) * 4, np.sin(np.deg2rad(90 + 72 * 3)) * 4, 0])
        h = Text("H").next_to(H)
        I = Dot([np.cos(np.deg2rad(90 + 72 * 4)) * 4, np.sin(np.deg2rad(90 + 72 * 4)) * 4, 0])
        i = Text("I").next_to(I)
        a1 = arc_from_points(C, E, F)
        a2 = arc_from_points(F, C, G)
        a3 = arc_from_points(G, F, H)
        a4 = arc_from_points(H, G, I)
        self.play(DrawArcWithCompass(cp, a1))
        self.play(Create(F), Create(f))
        self.play(FadeOut(a1))
        self.play(DrawArcWithCompass(cp, a2))
        self.play(Create(G), Create(g))
        self.play(FadeOut(a2))
        self.play(DrawArcWithCompass(cp, a3))
        self.play(Create(H), Create(h))
        self.play(FadeOut(a3))
        self.play(DrawArcWithCompass(cp, a4))
        self.play(Create(I), Create(i))
        self.play(FadeOut(a4))
        self.play(TransformCompass(cp, needle=[-10, 0, 0], pen=[-9, 0, 0], radius=6, direction=NORMAL))

        p = Polygon(C.get_center(), F.get_center(), G.get_center(), H.get_center(), I.get_center())
        self.play(Create(p))

        # self.play(Restore(self.camera.frame))
        self.wait()