from __future__ import annotations

from dataclasses import dataclass

from aixm.models.special_navigation_system_time_slice_type import (
    SpecialNavigationSystemTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SpecialNavigationSystemTimeSlice(SpecialNavigationSystemTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
