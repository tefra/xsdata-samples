from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.stand_marking_time_slice import StandMarkingTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class StandMarkingTimeSlicePropertyType:
    stand_marking_time_slice: StandMarkingTimeSlice = field(
        metadata={
            "name": "StandMarkingTimeSlice",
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
