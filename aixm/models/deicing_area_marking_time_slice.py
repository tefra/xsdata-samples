from __future__ import annotations

from dataclasses import dataclass

from aixm.models.deicing_area_marking_time_slice_type import (
    DeicingAreaMarkingTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class DeicingAreaMarkingTimeSlice(DeicingAreaMarkingTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
