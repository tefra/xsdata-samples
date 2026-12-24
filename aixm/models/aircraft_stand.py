from __future__ import annotations

from dataclasses import dataclass

from aixm.models.aircraft_stand_type import AircraftStandType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AircraftStand(AircraftStandType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
