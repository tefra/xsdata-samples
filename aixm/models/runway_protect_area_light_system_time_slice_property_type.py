from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.runway_protect_area_light_system_time_slice import (
    RunwayProtectAreaLightSystemTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayProtectAreaLightSystemTimeSlicePropertyType:
    runway_protect_area_light_system_time_slice: RunwayProtectAreaLightSystemTimeSlice = field(
        metadata={
            "name": "RunwayProtectAreaLightSystemTimeSlice",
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
