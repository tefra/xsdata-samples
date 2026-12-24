from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_approach_leg_type import AbstractApproachLegType
from aixm.models.initial_leg_time_slice_property_type import (
    InitialLegTimeSlicePropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class InitialLegType(AbstractApproachLegType):
    time_slice: list[InitialLegTimeSlicePropertyType] = field(
        default_factory=list,
        metadata={
            "name": "timeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "min_occurs": 1,
        },
    )
