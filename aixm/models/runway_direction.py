from __future__ import annotations

from dataclasses import dataclass

from aixm.models.runway_direction_type import RunwayDirectionType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayDirection(RunwayDirectionType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
