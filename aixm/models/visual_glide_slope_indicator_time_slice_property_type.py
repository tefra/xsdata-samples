from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.visual_glide_slope_indicator_time_slice import (
    VisualGlideSlopeIndicatorTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class VisualGlideSlopeIndicatorTimeSlicePropertyType:
    visual_glide_slope_indicator_time_slice: VisualGlideSlopeIndicatorTimeSlice = field(
        metadata={
            "name": "VisualGlideSlopeIndicatorTimeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
