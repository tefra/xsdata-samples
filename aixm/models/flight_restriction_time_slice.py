from __future__ import annotations

from dataclasses import dataclass

from aixm.models.flight_restriction_time_slice_type import (
    FlightRestrictionTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FlightRestrictionTimeSlice(FlightRestrictionTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
