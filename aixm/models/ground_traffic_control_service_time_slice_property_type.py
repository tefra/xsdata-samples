from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.ground_traffic_control_service_time_slice import (
    GroundTrafficControlServiceTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class GroundTrafficControlServiceTimeSlicePropertyType:
    ground_traffic_control_service_time_slice: GroundTrafficControlServiceTimeSlice = field(
        metadata={
            "name": "GroundTrafficControlServiceTimeSlice",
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
