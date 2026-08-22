import numpy as np
from manim import Dot


def get_angle_from_xaxis_0to360(A: Dot | np.array,
                                B: Dot | np.array,
                                degree: bool = True) -> float | int:
    """
    获取直线AB和正x轴的夹角
    Args:
        A：直线AB的起点
        B：直线AB的中点
        degree: True 返回角度，False 返回弧度
    """

    def to_np(point):
        if isinstance(point, Dot):
            return point.get_center()
        return np.asarray(point)

    a = to_np(A)
    b = to_np(B)
    vec = b - a
    dx, dy = vec[0], vec[1]
    rad = np.arctan2(dy, dx)
    if rad < 0:
        rad += 2 * np.pi
    if degree:
        return np.rad2deg(rad)
    return rad
