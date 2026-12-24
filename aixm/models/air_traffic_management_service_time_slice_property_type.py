from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.air_traffic_management_service_time_slice import (
    AirTrafficManagementServiceTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirTrafficManagementServiceTimeSlicePropertyType:
    air_traffic_management_service_time_slice: AirTrafficManagementServiceTimeSlice = field(
        metadata={
            "name": "AirTrafficManagementServiceTimeSlice",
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
