from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_marking_type import AbstractMarkingType
from aixm.models.airport_protection_area_marking_time_slice_property_type import (
    AirportProtectionAreaMarkingTimeSlicePropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirportProtectionAreaMarkingType(AbstractMarkingType):
    time_slice: list[AirportProtectionAreaMarkingTimeSlicePropertyType] = (
        field(
            default_factory=list,
            metadata={
                "name": "timeSlice",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
                "min_occurs": 1,
            },
        )
    )
