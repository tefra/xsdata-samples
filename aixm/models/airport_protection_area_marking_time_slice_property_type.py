from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.airport_protection_area_marking_time_slice import (
    AirportProtectionAreaMarkingTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirportProtectionAreaMarkingTimeSlicePropertyType:
    airport_protection_area_marking_time_slice: AirportProtectionAreaMarkingTimeSlice = field(
        metadata={
            "name": "AirportProtectionAreaMarkingTimeSlice",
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
