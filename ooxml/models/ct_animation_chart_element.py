from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_chart_build_step import StChartBuildStep

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtAnimationChartElement:
    class Meta:
        name = "CT_AnimationChartElement"

    series_idx: int = field(
        default=-1,
        metadata={
            "name": "seriesIdx",
            "type": "Attribute",
        },
    )
    category_idx: int = field(
        default=-1,
        metadata={
            "name": "categoryIdx",
            "type": "Attribute",
        },
    )
    bld_step: StChartBuildStep = field(
        metadata={
            "name": "bldStep",
            "type": "Attribute",
        }
    )
