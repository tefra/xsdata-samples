from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.safe_altitude_area_sector import SafeAltitudeAreaSector

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SafeAltitudeAreaSectorPropertyType(AbstractAixmpropertyType):
    safe_altitude_area_sector: SafeAltitudeAreaSector | None = field(
        metadata={
            "name": "SafeAltitudeAreaSector",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
