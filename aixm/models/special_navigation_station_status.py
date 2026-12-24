from __future__ import annotations

from dataclasses import dataclass

from aixm.models.special_navigation_station_status_type import (
    SpecialNavigationStationStatusType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SpecialNavigationStationStatus(SpecialNavigationStationStatusType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
