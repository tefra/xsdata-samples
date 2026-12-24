from __future__ import annotations

from dataclasses import dataclass

from aixm.models.secondary_surveillance_radar_type import (
    SecondarySurveillanceRadarType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SecondarySurveillanceRadar(SecondarySurveillanceRadarType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
