from __future__ import annotations

from dataclasses import dataclass

from aixm.models.taxi_holding_position_marking_time_slice_type import (
    TaxiHoldingPositionMarkingTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TaxiHoldingPositionMarkingTimeSlice(
    TaxiHoldingPositionMarkingTimeSliceType
):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
