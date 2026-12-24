from __future__ import annotations

from dataclasses import dataclass

from aixm.models.arrival_leg_time_slice_type import ArrivalLegTimeSliceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ArrivalLegTimeSlice(ArrivalLegTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
