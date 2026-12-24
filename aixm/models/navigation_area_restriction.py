from __future__ import annotations

from dataclasses import dataclass

from aixm.models.navigation_area_restriction_type import (
    NavigationAreaRestrictionType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class NavigationAreaRestriction(NavigationAreaRestrictionType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
