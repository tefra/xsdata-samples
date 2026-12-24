from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.intermediate_leg_time_slice import IntermediateLegTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class IntermediateLegTimeSlicePropertyType:
    intermediate_leg_time_slice: IntermediateLegTimeSlice = field(
        metadata={
            "name": "IntermediateLegTimeSlice",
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
