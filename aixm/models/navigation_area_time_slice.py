from __future__ import annotations

from dataclasses import dataclass

from aixm.models.navigation_area_time_slice_type import (
    NavigationAreaTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class NavigationAreaTimeSlice(NavigationAreaTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
