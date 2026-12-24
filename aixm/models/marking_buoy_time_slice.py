from __future__ import annotations

from dataclasses import dataclass

from aixm.models.marking_buoy_time_slice_type import MarkingBuoyTimeSliceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class MarkingBuoyTimeSlice(MarkingBuoyTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
