from manim import AnimationGroup, Create, Scene

from ..core import Compass


class CreateCompass(AnimationGroup):
    """
    播放创建圆规的动画
    Args:
        compass     目标圆规
        run_time    播放时间
        **kwargs
    """

    def __init__(self,
                 compass: Compass,
                 run_time: float | int = 0.5,
                 **kwargs
                 ):
        # 每个 object 都同时播放动画
        animations = [Create(submob) for submob in compass]
        super().__init__(*animations, run_time=run_time, **kwargs)
        self.compass = compass

    def clean_up_from_scene(self, scene: Scene):
        super().clean_up_from_scene(scene)
        # 移除所有 object
        for submob in self.compass:
            scene.remove(submob)
        scene.add(self.compass)  # 添加VGroup
        self.compass.update_objects()  # 刷新一次
