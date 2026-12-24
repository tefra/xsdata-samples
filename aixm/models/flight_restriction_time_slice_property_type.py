from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.flight_restriction_time_slice import (
    FlightRestrictionTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FlightRestrictionTimeSlicePropertyType:
    flight_restriction_time_slice: FlightRestrictionTimeSlice = field(
        metadata={
            "name": "FlightRestrictionTimeSlice",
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
