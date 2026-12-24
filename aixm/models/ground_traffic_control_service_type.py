from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_traffic_separation_service_type import (
    AbstractTrafficSeparationServiceType,
)
from aixm.models.ground_traffic_control_service_time_slice_property_type import (
    GroundTrafficControlServiceTimeSlicePropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class GroundTrafficControlServiceType(AbstractTrafficSeparationServiceType):
    time_slice: list[GroundTrafficControlServiceTimeSlicePropertyType] = field(
        default_factory=list,
        metadata={
            "name": "timeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "min_occurs": 1,
        },
    )
