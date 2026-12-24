from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_segment_leg_type import AbstractSegmentLegType
from aixm.models.arrival_leg_time_slice_property_type import (
    ArrivalLegTimeSlicePropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ArrivalLegType(AbstractSegmentLegType):
    time_slice: list[ArrivalLegTimeSlicePropertyType] = field(
        default_factory=list,
        metadata={
            "name": "timeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "min_occurs": 1,
        },
    )
