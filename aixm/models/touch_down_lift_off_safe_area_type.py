from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_airport_heliport_protection_area_type import (
    AbstractAirportHeliportProtectionAreaType,
)
from aixm.models.touch_down_lift_off_safe_area_time_slice_property_type import (
    TouchDownLiftOffSafeAreaTimeSlicePropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TouchDownLiftOffSafeAreaType(AbstractAirportHeliportProtectionAreaType):
    time_slice: list[TouchDownLiftOffSafeAreaTimeSlicePropertyType] = field(
        default_factory=list,
        metadata={
            "name": "timeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "min_occurs": 1,
        },
    )
