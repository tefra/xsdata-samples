from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.navigation_area_restriction_time_slice import (
    NavigationAreaRestrictionTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class NavigationAreaRestrictionTimeSlicePropertyType:
    navigation_area_restriction_time_slice: NavigationAreaRestrictionTimeSlice = field(
        metadata={
            "name": "NavigationAreaRestrictionTimeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
