from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.runway_element_time_slice import RunwayElementTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayElementTimeSlicePropertyType:
    runway_element_time_slice: RunwayElementTimeSlice = field(
        metadata={
            "name": "RunwayElementTimeSlice",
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
