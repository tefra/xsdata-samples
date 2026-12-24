from __future__ import annotations

from dataclasses import dataclass

from aixm.models.runway_protect_area_light_system_type import (
    RunwayProtectAreaLightSystemType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayProtectAreaLightSystem(RunwayProtectAreaLightSystemType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
