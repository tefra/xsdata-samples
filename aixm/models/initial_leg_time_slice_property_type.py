from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.initial_leg_time_slice import InitialLegTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class InitialLegTimeSlicePropertyType:
    initial_leg_time_slice: InitialLegTimeSlice = field(
        metadata={
            "name": "InitialLegTimeSlice",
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
