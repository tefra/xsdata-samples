from __future__ import annotations

from dataclasses import dataclass

from aixm.models.airport_clearance_service_type import (
    AirportClearanceServiceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirportClearanceService(AirportClearanceServiceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
