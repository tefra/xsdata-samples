from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_animation_chart_element import CtAnimationChartElement
from ooxml.models.ct_animation_dgm_element import CtAnimationDgmElement

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtAnimationElementChoice:
    class Meta:
        name = "CT_AnimationElementChoice"

    dgm_or_chart: CtAnimationDgmElement | CtAnimationChartElement = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "dgm",
                    "type": CtAnimationDgmElement,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "chart",
                    "type": CtAnimationChartElement,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        }
    )
