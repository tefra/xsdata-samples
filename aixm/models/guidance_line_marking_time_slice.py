from __future__ import annotations

from dataclasses import dataclass

from aixm.models.guidance_line_marking_time_slice_type import (
    GuidanceLineMarkingTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class GuidanceLineMarkingTimeSlice(GuidanceLineMarkingTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
