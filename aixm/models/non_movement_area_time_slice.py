from __future__ import annotations

from dataclasses import dataclass

from aixm.models.non_movement_area_time_slice_type import (
    NonMovementAreaTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class NonMovementAreaTimeSlice(NonMovementAreaTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
