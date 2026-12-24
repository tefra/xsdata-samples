from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_surveillance_radar_type import (
    AbstractSurveillanceRadarType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AbstractSurveillanceRadar(AbstractSurveillanceRadarType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
