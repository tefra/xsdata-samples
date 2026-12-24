from __future__ import annotations

from dataclasses import dataclass

from aixm.models.passenger_loading_bridge_type import (
    PassengerLoadingBridgeType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class PassengerLoadingBridge(PassengerLoadingBridgeType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
