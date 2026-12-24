from __future__ import annotations

from dataclasses import dataclass

from aixm.models.airport_supplies_service_type import (
    AirportSuppliesServiceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirportSuppliesService(AirportSuppliesServiceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
