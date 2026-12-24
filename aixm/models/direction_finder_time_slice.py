from __future__ import annotations

from dataclasses import dataclass

from aixm.models.direction_finder_time_slice_type import (
    DirectionFinderTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class DirectionFinderTimeSlice(DirectionFinderTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
