from __future__ import annotations

from dataclasses import dataclass

from aixm.models.authority_for_special_navigation_station_type import (
    AuthorityForSpecialNavigationStationType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AuthorityForSpecialNavigationStation(
    AuthorityForSpecialNavigationStationType
):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
