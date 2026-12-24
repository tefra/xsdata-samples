from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_marking_type import AbstractMarkingType
from aixm.models.guidance_line_marking_time_slice_property_type import (
    GuidanceLineMarkingTimeSlicePropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class GuidanceLineMarkingType(AbstractMarkingType):
    time_slice: list[GuidanceLineMarkingTimeSlicePropertyType] = field(
        default_factory=list,
        metadata={
            "name": "timeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "min_occurs": 1,
        },
    )
