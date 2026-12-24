from __future__ import annotations

from dataclasses import dataclass

from aixm.models.navigation_area_restriction_time_slice_type import (
    NavigationAreaRestrictionTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class NavigationAreaRestrictionTimeSlice(
    NavigationAreaRestrictionTimeSliceType
):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
