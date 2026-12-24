from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.navigation_area_sector import NavigationAreaSector

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class NavigationAreaSectorPropertyType(AbstractAixmpropertyType):
    navigation_area_sector: NavigationAreaSector | None = field(
        metadata={
            "name": "NavigationAreaSector",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
