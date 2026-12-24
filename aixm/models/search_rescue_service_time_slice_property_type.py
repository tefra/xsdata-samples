from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.search_rescue_service_time_slice import (
    SearchRescueServiceTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SearchRescueServiceTimeSlicePropertyType:
    search_rescue_service_time_slice: SearchRescueServiceTimeSlice = field(
        metadata={
            "name": "SearchRescueServiceTimeSlice",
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
