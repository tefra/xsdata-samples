from __future__ import annotations

from dataclasses import dataclass

from aixm.models.touch_down_lift_off_time_slice_type import (
    TouchDownLiftOffTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TouchDownLiftOffTimeSlice(TouchDownLiftOffTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
