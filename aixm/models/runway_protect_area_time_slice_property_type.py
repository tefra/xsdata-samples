from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.runway_protect_area_time_slice import (
    RunwayProtectAreaTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayProtectAreaTimeSlicePropertyType:
    runway_protect_area_time_slice: RunwayProtectAreaTimeSlice = field(
        metadata={
            "name": "RunwayProtectAreaTimeSlice",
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
