from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.aircraft_stand_time_slice import AircraftStandTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AircraftStandTimeSlicePropertyType:
    aircraft_stand_time_slice: AircraftStandTimeSlice = field(
        metadata={
            "name": "AircraftStandTimeSlice",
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
