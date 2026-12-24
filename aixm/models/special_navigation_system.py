from __future__ import annotations

from dataclasses import dataclass

from aixm.models.special_navigation_system_type import (
    SpecialNavigationSystemType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SpecialNavigationSystem(SpecialNavigationSystemType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
