from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.special_navigation_station_status import (
    SpecialNavigationStationStatus,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SpecialNavigationStationStatusPropertyType(AbstractAixmpropertyType):
    special_navigation_station_status: (
        SpecialNavigationStationStatus | None
    ) = field(
        metadata={
            "name": "SpecialNavigationStationStatus",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
