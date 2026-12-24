from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.non_movement_area_time_slice import NonMovementAreaTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class NonMovementAreaTimeSlicePropertyType:
    non_movement_area_time_slice: NonMovementAreaTimeSlice = field(
        metadata={
            "name": "NonMovementAreaTimeSlice",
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
