from manim import *


class Ruler(VGroup):
    config = {
        "color": GREY_A,
        "aspect_ratio": 0.1,
        "fill_opacity": 0.2,
        "stroke_opacity": 0.7,
        "stroke_width": 1
    }

    @classmethod
    def set_config(cls, **kwargs):
        cls.config.update(**kwargs)

    def __init__(self, base: Dot, theta: int | float, size: int | float):
        '''
        初始化圆规
        Args:
            base 基准点\n
            theta 角度\n
            size 大小\n
        '''
        super().__init__()
        self.base = Dot([0, 0, 0]).set_opacity(0)
        self.theta = 0  # degree
        self.size = 10
        self.rect = Rectangle(
            width=self.size,
            height=self.size * self.config.get("aspect_ratio"),
            fill_color=self.config["color"],
            fill_opacity=self.config["fill_opacity"],
            stroke_color=self.config["color"],
            stroke_opacity=0,
            stroke_width=4
        )
        self.line = Line(
            start=(self.size / -2, (self.size * self.config.get("aspect_ratio")) / 2, 0),
            end=(self.size / 2, (self.size * self.config.get("aspect_ratio")) / 2, 0),
            stroke_color=self.config["color"],
            stroke_opacity=self.config["stroke_opacity"],
            stroke_width=self.config["stroke_width"]
        )
        self.add(self.rect, self.line, self.base)
        self.update_params(base, theta, size)
        self.update_objects()

    def update_params(self, base: Dot, theta: int | float, size: int | float):
        if base is None:
            pass
        elif isinstance(base, Dot):
            self.base.become(base.copy()).set_opacity(0)
        elif isinstance(np.array(base), np.ndarray):
            self.base.become(Dot(base).copy()).set_opacity(0)
        else:
            raise ValueError("center must be a Dot or np.ndarray")
        if theta is None:
            pass
        elif isinstance(theta, (int, float)):
            self.theta = theta
        else:
            raise ValueError("theta must be a number")
        if size is None:
            pass
        elif isinstance(size, (int, float)):
            self.size = size
        else:
            raise ValueError("size must be a number")

    def update_objects(self):
        temp_rect = Rectangle(
            width=self.size,
            height=(self.size * self.config.get("aspect_ratio")),
            fill_color=self.config["color"],
            fill_opacity=self.config["fill_opacity"],
            stroke_color=self.config["color"],
            stroke_opacity=0,
            stroke_width=4
        )
        temp_line = Line(
            start=(self.size / 2, (self.size * self.config.get("aspect_ratio")) / 2, 0),
            end=(self.size / -2, (self.size * self.config.get("aspect_ratio")) / 2, 0),
            stroke_color=self.config["color"],
            stroke_opacity=self.config["stroke_opacity"],
            stroke_width=self.config["stroke_width"]
        )
        vec = self.base.get_center() - Dot([0, (self.size * self.config.get("aspect_ratio")) / 2, 0]).get_center()
        temp_rect.shift(vec)
        temp_line.shift(vec)
        temp_rect.rotate((np.deg2rad(self.theta)), about_point=self.base.get_center())
        temp_line.rotate((np.deg2rad(self.theta)), about_point=self.base.get_center())
        self.rect.become(temp_rect)
        self.line.become(temp_line)


from .animations import *

Ruler.Move = MoveRuler
Ruler.Rotate = RotateRuler
Ruler.RotateTo = RotateRulerTo

Ruler.Create = CreateRuler
Ruler.Transform = TransformRuler
Ruler.SetToLine = SetRulerToLine
Ruler.PutToLine = PutRulerToLine

Ruler.DrawLine = DrawLineWithRuler
