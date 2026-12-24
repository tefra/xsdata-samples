from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_radar_equipment_type import (
    AbstractRadarEquipmentType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AbstractSurveillanceRadarType(AbstractRadarEquipmentType):
    pass
