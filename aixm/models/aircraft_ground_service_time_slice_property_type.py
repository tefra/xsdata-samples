from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.aircraft_ground_service_time_slice import (
    AircraftGroundServiceTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AircraftGroundServiceTimeSlicePropertyType:
    aircraft_ground_service_time_slice: AircraftGroundServiceTimeSlice = field(
        metadata={
            "name": "AircraftGroundServiceTimeSlice",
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
