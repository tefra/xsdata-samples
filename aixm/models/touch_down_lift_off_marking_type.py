from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_marking_type import AbstractMarkingType
from aixm.models.touch_down_lift_off_marking_time_slice_property_type import (
    TouchDownLiftOffMarkingTimeSlicePropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TouchDownLiftOffMarkingType(AbstractMarkingType):
    time_slice: list[TouchDownLiftOffMarkingTimeSlicePropertyType] = field(
        default_factory=list,
        metadata={
            "name": "timeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "min_occurs": 1,
        },
    )
