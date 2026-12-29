from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_animation_chart_build_properties import (
    CtAnimationChartBuildProperties,
)
from ooxml.models.ct_animation_dgm_build_properties import (
    CtAnimationDgmBuildProperties,
)

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtAnimationGraphicalObjectBuildProperties:
    class Meta:
        name = "CT_AnimationGraphicalObjectBuildProperties"

    bld_dgm_or_bld_chart: (
        CtAnimationDgmBuildProperties | CtAnimationChartBuildProperties
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "bldDgm",
                    "type": CtAnimationDgmBuildProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "bldChart",
                    "type": CtAnimationChartBuildProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        }
    )
