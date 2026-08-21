from manim import *


class Compass(VGroup):
    def __init__(
            self,
            a: Dot | np.ndarray,
            b: Dot | np.ndarray,
            radius: int | float,
            direction: np.ndarray,
            **kwargs
    ):
        """
        初始化圆规。
        Args:
            a: 针尖位置 (Dot 或 numpy 数组)
            b: 笔尖位置 (Dot 或 numpy 数组)
            radius: 半径 (数字)
            direction: 头部朝向 (numpy 数组)
        """
        super().__init__(**kwargs)

        # 辅助占位对象
        self.niddle = Dot(np.array([0, 0, 0])).set_opacity(0)
        self.pen = Dot(np.array([0, 0, 0])).set_opacity(0)
        self.radius = 1
        self.direction = NORMAL
        self.head = Dot(np.array([0, 0, 0])).set_opacity(0)
        self.leg_1 = Dot(np.array([0, 0, 0]))
        self.leg_2 = Dot(np.array([0, 0, 0]))
        self.circle_1 = Dot(np.array([0, 0, 0]))
        self.circle_2 = Dot(np.array([0, 0, 0]))
        self.line = Dot(np.array([0, 0, 0]))

        if a is None or b is None or radius is None or direction is None:
            raise ValueError("a, b, radius and direction must be provided")

        self.update_params(a, b, radius, direction)
        self.update_objects()
        if self.niddle not in self.submobjects:
            self.add(
                self.leg_1,
                self.leg_2,
                self.circle_1,
                self.circle_2,
                self.line,
                self.niddle,
                self.pen,
                self.head,
            )

    def update_params(
            self,
            a: Dot | np.ndarray,
            b: Dot | np.ndarray,
            radius: int | float,
            direction: np.ndarray,
    ):
        if a is not None:
            if isinstance(a, Dot):
                self.niddle.become(a.copy()).set_opacity(0)
            elif isinstance(a, (list, tuple, np.ndarray)):
                self.niddle.become(Dot(np.array(a)).copy()).set_opacity(0)
            else:
                raise ValueError("a must be a Dot or np.ndarray")

        if b is not None:
            if isinstance(b, Dot):
                self.pen.become(b.copy()).set_opacity(0)
            elif isinstance(b, (list, tuple, np.ndarray)):
                self.pen.become(Dot(np.array(b)).copy()).set_opacity(0)
            else:
                raise ValueError("b must be a Dot or np.ndarray")

        if radius is not None:
            if isinstance(radius, (int, float)):
                self.radius = radius
            else:
                raise ValueError("radius must be a number")

        if direction is not None:
            if np.array_equal(direction, NORMAL):
                self.direction = NORMAL
            elif np.array_equal(direction, UP):
                self.direction = UP
            elif np.array_equal(direction, DOWN):
                self.direction = DOWN
            elif np.array_equal(direction, LEFT):
                self.direction = LEFT
            elif np.array_equal(direction, RIGHT):
                self.direction = RIGHT
            else:
                raise ValueError("Direction must be UP, DOWN, LEFT, RIGHT, NORMAL")

    def update_objects(self):
        pos_a = np.array(
            self.niddle.get_center() if isinstance(self.niddle, Dot) else self.niddle
        )
        pos_b = np.array(
            self.pen.get_center() if isinstance(self.pen, Dot) else self.pen
        )
        if np.linalg.norm(pos_a - pos_b) < 1e-6:
            return
        head_point = self._calc_head()
        if head_point is not None:
            self.head.become(head_point).set_opacity(0)
        c1, c2 = self._calc_circles()
        self.circle_1.become(c1)
        self.circle_2.become(c2)
        line_obj = self._calc_line()
        if line_obj is not None:
            self.line.become(line_obj)
        leg1 = self._calc_polygon(self.niddle, RED)
        leg2 = self._calc_polygon(self.pen, YELLOW)
        if leg1 is not None:
            self.leg_1.become(leg1)
        if leg2 is not None:
            self.leg_2.become(leg2)

    def _calc_head(self):
        # vibe coding 的头部位置返回，我看不懂，不建议改
        a = np.array(self.niddle.get_center())
        b = np.array(self.pen.get_center())
        r = self.radius
        ab_vec = b - a
        d = np.linalg.norm(ab_vec)
        if d > 2 * r or d == 0:
            return Dot(np.array([0, 0, 0]), radius=0)
        # 计算中点
        mid = (a + b) / 2
        # 单位向量
        u = ab_vec / d
        # 垂直向量
        perp = np.array([-u[1], u[0], 0])
        # 半距离
        half = d / 2.0
        h = np.sqrt(max(0, r ** 2 - half ** 2))
        # 两个交点
        p1 = mid + h * perp
        p2 = mid - h * perp
        # 根据方向选择交点
        if np.array_equal(self.direction, NORMAL):
            # 默认返回第一个交点（与原来一致）
            return Dot(p1)
        # 非 NORMAL 方向
        if np.array_equal(self.direction, UP):
            chosen = p1 if p1[1] > p2[1] else p2
        elif np.array_equal(self.direction, DOWN):
            chosen = p1 if p1[1] < p2[1] else p2
        elif np.array_equal(self.direction, LEFT):
            chosen = p1 if p1[0] < p2[0] else p2
        else:  # RIGHT
            chosen = p1 if p1[0] > p2[0] else p2
        return Dot(chosen)

    def _calc_circles(self):
        r = self.radius
        center = self.head.get_center()
        c1 = Circle(
            radius=r / 20,
            color=WHITE,
            fill_opacity=1,
            stroke_opacity=1,
            stroke_width=0.8 * r,
        ).move_to(center)
        c2 = Circle(
            radius=1.3 * (r / 20),
            color=WHITE,
            fill_opacity=0,
            stroke_opacity=1,
            stroke_width=0.8 * r,
        ).move_to(center)
        return c1, c2

    def _calc_line(self):
        a = self.niddle.get_center()
        b = self.pen.get_center()
        mid_point = (a + b) / 2
        center = self.head.get_center()
        r = self.radius

        vec_mc = center - mid_point
        length_mc = np.linalg.norm(vec_mc)
        if length_mc == 0:
            return None

        unit_vec = vec_mc / length_mc
        extension_length = 2.4 * (r / 20)
        end_point = center + unit_vec * extension_length

        return Line(
            center,
            end_point,
            color=WHITE,
            fill_opacity=1,
            stroke_opacity=1,
            stroke_width=2 * r,
        )

    def _calc_polygon(self, point_obj, fill_color):
        # vibe coding 我根本看不懂，不建议改
        a = np.array(point_obj.get_center())
        b = np.array(self.head.get_center())
        mid_point = np.array((self.niddle.get_center() + self.pen.get_center()) / 2)
        r = self.radius

        ab_vec = b - a
        dist_ab = np.linalg.norm(ab_vec)
        if dist_ab == 0:
            return None

        u_parallel = ab_vec / dist_ab
        am_vec = mid_point - a
        projection_factor = np.dot(am_vec, ab_vec) / (dist_ab ** 2)
        h = a + projection_factor * ab_vec

        hm_vec = mid_point - h
        dist_hm = np.linalg.norm(hm_vec)
        if dist_hm > 1e-6:
            u_perp = -hm_vec / dist_hm
        else:
            u_perp = np.array([-u_parallel[1], u_parallel[0], 0])

        a_temp = a + u_perp * (r / 35.0)
        c = a_temp + u_parallel * (r / 25.0)
        d = c + u_parallel * (r - (r / 25.0))

        return Polygon(
            b,
            a,
            c,
            d,
            color=fill_color,
            fill_opacity=0.7,
            stroke_opacity=0,
        )


from .animations import *

Compass.MoveNiddle = MoveCompassNiddle
Compass.MovePen = MoveCompassPen
Compass.Rotate = RotateCompass
Compass.RotateTo = RotateCompassTo

Compass.Create = CreateCompass
Compass.Transform = TransformCompass
Compass.Set = SetCompass
Compass.Put = PutCompass

Compass.DrawArc = DrawArcWithCompass
Compass.PutAway = PutAwayCompass
Compass.PrepareEntrance = PrepCompassEntrance
