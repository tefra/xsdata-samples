from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.departure_leg_time_slice import DepartureLegTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class DepartureLegTimeSlicePropertyType:
    departure_leg_time_slice: DepartureLegTimeSlice = field(
        metadata={
            "name": "DepartureLegTimeSlice",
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
