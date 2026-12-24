from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.airport_heliport_collocation_time_slice import (
    AirportHeliportCollocationTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirportHeliportCollocationTimeSlicePropertyType:
    airport_heliport_collocation_time_slice: AirportHeliportCollocationTimeSlice = field(
        metadata={
            "name": "AirportHeliportCollocationTimeSlice",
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
