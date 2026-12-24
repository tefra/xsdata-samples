from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.passenger_loading_bridge_time_slice import (
    PassengerLoadingBridgeTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class PassengerLoadingBridgeTimeSlicePropertyType:
    passenger_loading_bridge_time_slice: PassengerLoadingBridgeTimeSlice = (
        field(
            metadata={
                "name": "PassengerLoadingBridgeTimeSlice",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
            }
        )
    )
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
