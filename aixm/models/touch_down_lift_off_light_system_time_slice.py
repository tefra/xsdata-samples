from __future__ import annotations

from dataclasses import dataclass

from aixm.models.touch_down_lift_off_light_system_time_slice_type import (
    TouchDownLiftOffLightSystemTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TouchDownLiftOffLightSystemTimeSlice(
    TouchDownLiftOffLightSystemTimeSliceType
):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
