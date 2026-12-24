from __future__ import annotations

from dataclasses import dataclass

from aixm.models.taxi_holding_position_light_system_time_slice_type import (
    TaxiHoldingPositionLightSystemTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TaxiHoldingPositionLightSystemTimeSlice(
    TaxiHoldingPositionLightSystemTimeSliceType
):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
