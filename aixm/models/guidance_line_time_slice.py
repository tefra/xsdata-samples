from __future__ import annotations

from dataclasses import dataclass

from aixm.models.guidance_line_time_slice_type import GuidanceLineTimeSliceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class GuidanceLineTimeSlice(GuidanceLineTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
