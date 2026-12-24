from __future__ import annotations

from dataclasses import dataclass

from aixm.models.primary_surveillance_radar_time_slice_type import (
    PrimarySurveillanceRadarTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class PrimarySurveillanceRadarTimeSlice(PrimarySurveillanceRadarTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
