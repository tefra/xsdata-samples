from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_service_type import AbstractServiceType
from aixm.models.air_traffic_management_service_time_slice_property_type import (
    AirTrafficManagementServiceTimeSlicePropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirTrafficManagementServiceType(AbstractServiceType):
    time_slice: list[AirTrafficManagementServiceTimeSlicePropertyType] = field(
        default_factory=list,
        metadata={
            "name": "timeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "min_occurs": 1,
        },
    )
