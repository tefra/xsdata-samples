from __future__ import annotations

from dataclasses import dataclass

from aixm.models.change_over_point_time_slice_type import (
    ChangeOverPointTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ChangeOverPointTimeSlice(ChangeOverPointTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
