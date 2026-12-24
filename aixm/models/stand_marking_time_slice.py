from __future__ import annotations

from dataclasses import dataclass

from aixm.models.stand_marking_time_slice_type import StandMarkingTimeSliceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class StandMarkingTimeSlice(StandMarkingTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
