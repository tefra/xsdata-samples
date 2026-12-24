from __future__ import annotations

from dataclasses import dataclass

from aixm.models.runway_protect_area_light_system_time_slice_type import (
    RunwayProtectAreaLightSystemTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayProtectAreaLightSystemTimeSlice(
    RunwayProtectAreaLightSystemTimeSliceType
):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
