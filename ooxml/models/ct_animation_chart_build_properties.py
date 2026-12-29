from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_animation_chart_build_type import (
    StAnimationChartBuildType,
)

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtAnimationChartBuildProperties:
    class Meta:
        name = "CT_AnimationChartBuildProperties"

    bld: StAnimationChartBuildType = field(
        default=StAnimationChartBuildType.ALL_AT_ONCE,
        metadata={
            "type": "Attribute",
        },
    )
    anim_bg: bool = field(
        default=True,
        metadata={
            "name": "animBg",
            "type": "Attribute",
        },
    )
