from __future__ import annotations

from dataclasses import dataclass

from aixm.models.missed_approach_leg_time_slice_type import (
    MissedApproachLegTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class MissedApproachLegTimeSlice(MissedApproachLegTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
