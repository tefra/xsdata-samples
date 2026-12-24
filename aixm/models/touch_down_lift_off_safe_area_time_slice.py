from __future__ import annotations

from dataclasses import dataclass

from aixm.models.touch_down_lift_off_safe_area_time_slice_type import (
    TouchDownLiftOffSafeAreaTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TouchDownLiftOffSafeAreaTimeSlice(TouchDownLiftOffSafeAreaTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
