from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmfeature_type import AbstractAixmfeatureType
from aixm.models.runway_time_slice_property_type import (
    RunwayTimeSlicePropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayType(AbstractAixmfeatureType):
    time_slice: list[RunwayTimeSlicePropertyType] = field(
        default_factory=list,
        metadata={
            "name": "timeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "min_occurs": 1,
        },
    )
