from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.navigation_area_time_slice import NavigationAreaTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class NavigationAreaTimeSlicePropertyType:
    navigation_area_time_slice: NavigationAreaTimeSlice = field(
        metadata={
            "name": "NavigationAreaTimeSlice",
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
