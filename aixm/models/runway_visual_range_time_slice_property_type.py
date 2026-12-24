from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.runway_visual_range_time_slice import (
    RunwayVisualRangeTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayVisualRangeTimeSlicePropertyType:
    runway_visual_range_time_slice: RunwayVisualRangeTimeSlice = field(
        metadata={
            "name": "RunwayVisualRangeTimeSlice",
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
