from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.runway_direction_light_system_time_slice import (
    RunwayDirectionLightSystemTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayDirectionLightSystemTimeSlicePropertyType:
    runway_direction_light_system_time_slice: RunwayDirectionLightSystemTimeSlice = field(
        metadata={
            "name": "RunwayDirectionLightSystemTimeSlice",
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
