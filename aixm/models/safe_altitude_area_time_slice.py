from __future__ import annotations

from dataclasses import dataclass

from aixm.models.safe_altitude_area_time_slice_type import (
    SafeAltitudeAreaTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SafeAltitudeAreaTimeSlice(SafeAltitudeAreaTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
