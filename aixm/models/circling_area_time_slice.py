from __future__ import annotations

from dataclasses import dataclass

from aixm.models.circling_area_time_slice_type import CirclingAreaTimeSliceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class CirclingAreaTimeSlice(CirclingAreaTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
