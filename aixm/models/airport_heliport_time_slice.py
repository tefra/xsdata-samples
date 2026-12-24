from __future__ import annotations

from dataclasses import dataclass

from aixm.models.airport_heliport_time_slice_type import (
    AirportHeliportTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirportHeliportTimeSlice(AirportHeliportTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
