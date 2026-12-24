from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.taxi_holding_position_time_slice import (
    TaxiHoldingPositionTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TaxiHoldingPositionTimeSlicePropertyType:
    taxi_holding_position_time_slice: TaxiHoldingPositionTimeSlice = field(
        metadata={
            "name": "TaxiHoldingPositionTimeSlice",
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
