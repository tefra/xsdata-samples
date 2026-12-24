from __future__ import annotations

from dataclasses import dataclass

from aixm.models.airport_hot_spot_type import AirportHotSpotType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirportHotSpot(AirportHotSpotType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
