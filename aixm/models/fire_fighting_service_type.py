from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_airport_ground_service_type import (
    AbstractAirportGroundServiceType,
)
from aixm.models.fire_fighting_service_time_slice_property_type import (
    FireFightingServiceTimeSlicePropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FireFightingServiceType(AbstractAirportGroundServiceType):
    time_slice: list[FireFightingServiceTimeSlicePropertyType] = field(
        default_factory=list,
        metadata={
            "name": "timeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "min_occurs": 1,
        },
    )
