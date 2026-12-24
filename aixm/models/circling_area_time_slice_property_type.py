from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.circling_area_time_slice import CirclingAreaTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class CirclingAreaTimeSlicePropertyType:
    circling_area_time_slice: CirclingAreaTimeSlice = field(
        metadata={
            "name": "CirclingAreaTimeSlice",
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
