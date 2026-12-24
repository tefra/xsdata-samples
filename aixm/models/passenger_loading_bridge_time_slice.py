from __future__ import annotations

from dataclasses import dataclass

from aixm.models.passenger_loading_bridge_time_slice_type import (
    PassengerLoadingBridgeTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class PassengerLoadingBridgeTimeSlice(PassengerLoadingBridgeTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
