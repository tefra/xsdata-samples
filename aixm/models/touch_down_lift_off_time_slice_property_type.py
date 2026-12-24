from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.touch_down_lift_off_time_slice import (
    TouchDownLiftOffTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TouchDownLiftOffTimeSlicePropertyType:
    touch_down_lift_off_time_slice: TouchDownLiftOffTimeSlice = field(
        metadata={
            "name": "TouchDownLiftOffTimeSlice",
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
