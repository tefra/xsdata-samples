from __future__ import annotations

from dataclasses import dataclass

from aixm.models.taxi_holding_position_time_slice_type import (
    TaxiHoldingPositionTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TaxiHoldingPositionTimeSlice(TaxiHoldingPositionTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
