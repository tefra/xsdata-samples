from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_ground_light_system_type import (
    AbstractGroundLightSystemType,
)
from aixm.models.taxi_holding_position_light_system_time_slice_property_type import (
    TaxiHoldingPositionLightSystemTimeSlicePropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TaxiHoldingPositionLightSystemType(AbstractGroundLightSystemType):
    time_slice: list[TaxiHoldingPositionLightSystemTimeSlicePropertyType] = (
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
