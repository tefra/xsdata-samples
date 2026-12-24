from __future__ import annotations

from dataclasses import dataclass

from aixm.models.surveillance_ground_station_type import (
    SurveillanceGroundStationType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SurveillanceGroundStation(SurveillanceGroundStationType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
