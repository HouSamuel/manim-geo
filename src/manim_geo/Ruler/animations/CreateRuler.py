from manim import AnimationGroup, Create, Scene

from ..core import Ruler


class CreateRuler(AnimationGroup):
    """
    播放创建尺子的动画
    Args:
        ruler       目标尺子
        run_time    播放时间
        **kwargs
    """

    def __init__(self,
                 ruler: Ruler,
                 run_time: float | int = 0.5,
                 **kwargs
                 ):
        # 每个 object 都同时播放动画
        animations = [Create(submob) for submob in ruler]
        super().__init__(*animations, run_time=run_time, **kwargs)
        self.ruler = ruler

    def clean_up_from_scene(self, scene: Scene):
        super().clean_up_from_scene(scene)
        # 移除所有 object
        for submob in self.ruler:
            scene.remove(submob)
        scene.add(self.ruler)  # 添加VGroup
        self.ruler.update_objects()  # 刷新一次
