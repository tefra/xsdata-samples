from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.airport_supplies_service_time_slice import (
    AirportSuppliesServiceTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirportSuppliesServiceTimeSlicePropertyType:
    airport_supplies_service_time_slice: AirportSuppliesServiceTimeSlice = (
        field(
            metadata={
                "name": "AirportSuppliesServiceTimeSlice",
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
