from __future__ import annotations

from dataclasses import dataclass

from aixm.models.navaid_component_type import NavaidComponentType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class NavaidComponent(NavaidComponentType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
