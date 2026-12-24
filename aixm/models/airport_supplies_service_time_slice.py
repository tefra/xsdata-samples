from __future__ import annotations

from dataclasses import dataclass

from aixm.models.airport_supplies_service_time_slice_type import (
    AirportSuppliesServiceTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirportSuppliesServiceTimeSlice(AirportSuppliesServiceTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
