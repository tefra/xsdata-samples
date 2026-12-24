from __future__ import annotations

from dataclasses import dataclass

from aixm.models.runway_direction_light_system_time_slice_type import (
    RunwayDirectionLightSystemTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayDirectionLightSystemTimeSlice(
    RunwayDirectionLightSystemTimeSliceType
):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
