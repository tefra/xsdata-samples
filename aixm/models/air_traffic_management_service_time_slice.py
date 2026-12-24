from __future__ import annotations

from dataclasses import dataclass

from aixm.models.air_traffic_management_service_time_slice_type import (
    AirTrafficManagementServiceTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirTrafficManagementServiceTimeSlice(
    AirTrafficManagementServiceTimeSliceType
):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
