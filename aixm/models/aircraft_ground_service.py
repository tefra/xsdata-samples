from __future__ import annotations

from dataclasses import dataclass

from aixm.models.aircraft_ground_service_type import AircraftGroundServiceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AircraftGroundService(AircraftGroundServiceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
