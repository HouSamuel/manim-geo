import numpy as np
from manim import Dot


def get_angle_from_three_dot(p0: Dot | np.array,
                             p1: Dot | np.array,
                             p2: Dot | np.array,
                             degree: bool = True) -> float | int:
    """
    计算三点夹角 ∠p1‑p0‑p2，p0 为角顶点
    输入可以是 Dot  或者 np.ndarray 坐标
    Args:
        p1: 点1
        p0: 顶点
        p2: 点2
        degree: True 返回角度，False 返回弧度
    """

    def to_np(point):
        if isinstance(point, Dot):
            return point.get_center()
        else:
            return np.asarray(point)

    p0_ = to_np(p0)
    p1_ = to_np(p1)
    p2_ = to_np(p2)
    vec_a = p1_ - p0_
    vec_b = p2_ - p0_
    dot_prod = np.dot(vec_a, vec_b)
    norm_a = np.linalg.norm(vec_a)
    norm_b = np.linalg.norm(vec_b)
    if norm_a < 1e-12 or norm_b < 1e-12:
        return 0.0
    cos_theta = dot_prod / (norm_a * norm_b)
    cos_theta = np.clip(cos_theta, -1.0, 1.0)
    rad = np.arccos(cos_theta)
    if degree:
        return np.rad2deg(rad)
    return rad
