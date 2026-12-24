from __future__ import annotations

from dataclasses import dataclass

from aixm.models.passenger_service_time_slice_type import (
    PassengerServiceTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class PassengerServiceTimeSlice(PassengerServiceTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
