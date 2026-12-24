from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.special_navigation_station_time_slice import (
    SpecialNavigationStationTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SpecialNavigationStationTimeSlicePropertyType:
    special_navigation_station_time_slice: SpecialNavigationStationTimeSlice = field(
        metadata={
            "name": "SpecialNavigationStationTimeSlice",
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
