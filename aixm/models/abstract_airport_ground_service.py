from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_airport_ground_service_type import (
    AbstractAirportGroundServiceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AbstractAirportGroundService(AbstractAirportGroundServiceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
