from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.touch_down_lift_off_safe_area_time_slice import (
    TouchDownLiftOffSafeAreaTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TouchDownLiftOffSafeAreaTimeSlicePropertyType:
    touch_down_lift_off_safe_area_time_slice: TouchDownLiftOffSafeAreaTimeSlice = field(
        metadata={
            "name": "TouchDownLiftOffSafeAreaTimeSlice",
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
