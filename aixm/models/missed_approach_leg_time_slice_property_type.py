from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.missed_approach_leg_time_slice import (
    MissedApproachLegTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class MissedApproachLegTimeSlicePropertyType:
    missed_approach_leg_time_slice: MissedApproachLegTimeSlice = field(
        metadata={
            "name": "MissedApproachLegTimeSlice",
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
