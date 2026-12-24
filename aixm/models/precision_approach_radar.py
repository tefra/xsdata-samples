from __future__ import annotations

from dataclasses import dataclass

from aixm.models.precision_approach_radar_type import (
    PrecisionApproachRadarType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class PrecisionApproachRadar(PrecisionApproachRadarType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
