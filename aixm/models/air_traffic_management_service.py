from __future__ import annotations

from dataclasses import dataclass

from aixm.models.air_traffic_management_service_type import (
    AirTrafficManagementServiceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirTrafficManagementService(AirTrafficManagementServiceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
