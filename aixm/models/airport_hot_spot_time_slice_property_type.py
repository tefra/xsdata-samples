from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.airport_hot_spot_time_slice import AirportHotSpotTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirportHotSpotTimeSlicePropertyType:
    airport_hot_spot_time_slice: AirportHotSpotTimeSlice = field(
        metadata={
            "name": "AirportHotSpotTimeSlice",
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
