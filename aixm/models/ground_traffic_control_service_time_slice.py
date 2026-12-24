from __future__ import annotations

from dataclasses import dataclass

from aixm.models.ground_traffic_control_service_time_slice_type import (
    GroundTrafficControlServiceTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class GroundTrafficControlServiceTimeSlice(
    GroundTrafficControlServiceTimeSliceType
):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
