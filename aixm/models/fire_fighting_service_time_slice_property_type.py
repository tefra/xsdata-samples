from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.fire_fighting_service_time_slice import (
    FireFightingServiceTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FireFightingServiceTimeSlicePropertyType:
    fire_fighting_service_time_slice: FireFightingServiceTimeSlice = field(
        metadata={
            "name": "FireFightingServiceTimeSlice",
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
