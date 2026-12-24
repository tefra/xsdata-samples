from __future__ import annotations

from dataclasses import dataclass

from aixm.models.runway_protect_area_type import RunwayProtectAreaType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayProtectArea(RunwayProtectAreaType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
