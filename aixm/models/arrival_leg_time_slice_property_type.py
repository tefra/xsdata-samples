from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.arrival_leg_time_slice import ArrivalLegTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ArrivalLegTimeSlicePropertyType:
    arrival_leg_time_slice: ArrivalLegTimeSlice = field(
        metadata={
            "name": "ArrivalLegTimeSlice",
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
