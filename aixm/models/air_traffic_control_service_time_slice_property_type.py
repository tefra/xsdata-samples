from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.air_traffic_control_service_time_slice import (
    AirTrafficControlServiceTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirTrafficControlServiceTimeSlicePropertyType:
    air_traffic_control_service_time_slice: AirTrafficControlServiceTimeSlice = field(
        metadata={
            "name": "AirTrafficControlServiceTimeSlice",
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
