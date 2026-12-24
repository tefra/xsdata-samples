from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.runway_marking_time_slice import RunwayMarkingTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayMarkingTimeSlicePropertyType:
    runway_marking_time_slice: RunwayMarkingTimeSlice = field(
        metadata={
            "name": "RunwayMarkingTimeSlice",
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
