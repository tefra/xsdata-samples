from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.runway_direction_time_slice import RunwayDirectionTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayDirectionTimeSlicePropertyType:
    runway_direction_time_slice: RunwayDirectionTimeSlice = field(
        metadata={
            "name": "RunwayDirectionTimeSlice",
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
