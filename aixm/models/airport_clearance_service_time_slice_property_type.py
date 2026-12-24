from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.airport_clearance_service_time_slice import (
    AirportClearanceServiceTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirportClearanceServiceTimeSlicePropertyType:
    airport_clearance_service_time_slice: AirportClearanceServiceTimeSlice = (
        field(
            metadata={
                "name": "AirportClearanceServiceTimeSlice",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
            }
        )
    )
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
