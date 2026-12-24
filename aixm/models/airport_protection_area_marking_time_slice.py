from __future__ import annotations

from dataclasses import dataclass

from aixm.models.airport_protection_area_marking_time_slice_type import (
    AirportProtectionAreaMarkingTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirportProtectionAreaMarkingTimeSlice(
    AirportProtectionAreaMarkingTimeSliceType
):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
