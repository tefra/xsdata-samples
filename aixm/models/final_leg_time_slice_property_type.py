from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.final_leg_time_slice import FinalLegTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FinalLegTimeSlicePropertyType:
    final_leg_time_slice: FinalLegTimeSlice = field(
        metadata={
            "name": "FinalLegTimeSlice",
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
