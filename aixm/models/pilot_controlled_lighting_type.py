from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmfeature_type import AbstractAixmfeatureType
from aixm.models.pilot_controlled_lighting_time_slice_property_type import (
    PilotControlledLightingTimeSlicePropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class PilotControlledLightingType(AbstractAixmfeatureType):
    time_slice: list[PilotControlledLightingTimeSlicePropertyType] = field(
        default_factory=list,
        metadata={
            "name": "timeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "min_occurs": 1,
        },
    )
