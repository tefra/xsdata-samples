from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.touch_down_lift_off_marking_time_slice import (
    TouchDownLiftOffMarkingTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TouchDownLiftOffMarkingTimeSlicePropertyType:
    touch_down_lift_off_marking_time_slice: TouchDownLiftOffMarkingTimeSlice = field(
        metadata={
            "name": "TouchDownLiftOffMarkingTimeSlice",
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
