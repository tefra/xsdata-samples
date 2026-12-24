from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_airport_ground_service_type import (
    AbstractAirportGroundServiceType,
)
from aixm.models.airport_supplies_service_time_slice_property_type import (
    AirportSuppliesServiceTimeSlicePropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirportSuppliesServiceType(AbstractAirportGroundServiceType):
    time_slice: list[AirportSuppliesServiceTimeSlicePropertyType] = field(
        default_factory=list,
        metadata={
            "name": "timeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "min_occurs": 1,
        },
    )
