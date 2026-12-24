from __future__ import annotations

from dataclasses import dataclass

from aixm.models.designated_point_time_slice_type import (
    DesignatedPointTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class DesignatedPointTimeSlice(DesignatedPointTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
