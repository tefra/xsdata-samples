from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_segment_leg_type import AbstractSegmentLegType
from aixm.models.departure_leg_time_slice_property_type import (
    DepartureLegTimeSlicePropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class DepartureLegType(AbstractSegmentLegType):
    time_slice: list[DepartureLegTimeSlicePropertyType] = field(
        default_factory=list,
        metadata={
            "name": "timeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "min_occurs": 1,
        },
    )
