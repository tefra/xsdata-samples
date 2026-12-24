from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.special_navigation_system_time_slice import (
    SpecialNavigationSystemTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SpecialNavigationSystemTimeSlicePropertyType:
    special_navigation_system_time_slice: SpecialNavigationSystemTimeSlice = (
        field(
            metadata={
                "name": "SpecialNavigationSystemTimeSlice",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
            }
        )
    )
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
