from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.runway_time_slice import RunwayTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayTimeSlicePropertyType:
    runway_time_slice: RunwayTimeSlice = field(
        metadata={
            "name": "RunwayTimeSlice",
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
