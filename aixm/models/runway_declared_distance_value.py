from __future__ import annotations

from dataclasses import dataclass

from aixm.models.runway_declared_distance_value_type import (
    RunwayDeclaredDistanceValueType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayDeclaredDistanceValue(RunwayDeclaredDistanceValueType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
