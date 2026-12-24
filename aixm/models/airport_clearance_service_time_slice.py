from __future__ import annotations

from dataclasses import dataclass

from aixm.models.airport_clearance_service_time_slice_type import (
    AirportClearanceServiceTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirportClearanceServiceTimeSlice(AirportClearanceServiceTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
