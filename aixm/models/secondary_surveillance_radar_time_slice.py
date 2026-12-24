from __future__ import annotations

from dataclasses import dataclass

from aixm.models.secondary_surveillance_radar_time_slice_type import (
    SecondarySurveillanceRadarTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SecondarySurveillanceRadarTimeSlice(
    SecondarySurveillanceRadarTimeSliceType
):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
