from __future__ import annotations

from dataclasses import dataclass

from aixm.models.final_leg_time_slice_type import FinalLegTimeSliceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FinalLegTimeSlice(FinalLegTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
