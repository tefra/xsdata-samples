from __future__ import annotations

from dataclasses import dataclass

from aixm.models.special_navigation_station_type import (
    SpecialNavigationStationType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SpecialNavigationStation(SpecialNavigationStationType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
