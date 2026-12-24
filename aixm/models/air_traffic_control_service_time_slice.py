from __future__ import annotations

from dataclasses import dataclass

from aixm.models.air_traffic_control_service_time_slice_type import (
    AirTrafficControlServiceTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirTrafficControlServiceTimeSlice(AirTrafficControlServiceTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
