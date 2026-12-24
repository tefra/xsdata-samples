from __future__ import annotations

from dataclasses import dataclass

from aixm.models.precision_approach_radar_time_slice_type import (
    PrecisionApproachRadarTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class PrecisionApproachRadarTimeSlice(PrecisionApproachRadarTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
