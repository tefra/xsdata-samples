from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.distance_indication_time_slice import (
    DistanceIndicationTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class DistanceIndicationTimeSlicePropertyType:
    distance_indication_time_slice: DistanceIndicationTimeSlice = field(
        metadata={
            "name": "DistanceIndicationTimeSlice",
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
