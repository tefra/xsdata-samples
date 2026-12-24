from __future__ import annotations

from dataclasses import dataclass

from aixm.models.approach_lighting_system_type import (
    ApproachLightingSystemType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ApproachLightingSystem(ApproachLightingSystemType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
